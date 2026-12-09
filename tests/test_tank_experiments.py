import csv
from fractions import Fraction
from io import StringIO

import pytest
from fastapi.testclient import TestClient

from farm.agents import model_format, return_fee_check
from farm.app import create_app
from farm.budget_repair import FarmBudgetDraft
from farm.contracts import apply_contract_action
from farm.engine import deliver, farm_work, new_game, publish_news, settle, validate_decision
from farm.schema import Config, ContractAction, Decision
from farm.views import metrics, observation
from farm.water_budget import WaterBudgetError


def test_private_reserve_can_fund_the_next_round_without_a_delivery():
    s = new_game(Config(tank_capacity=5))
    a = s['agents']['A']
    a['request'] = 7
    deliver(s)
    s['phase'] = 4
    first = Decision(new_plants=[{'count': 1, 'water_per_plant': '1.5'}])
    validate_decision(s, 'A', first)
    farm_work(s, 'A', first)
    settle(s)
    assert (a['tank'], a['returned'], a['delivery_fee'], a['return_fee']) == (5, Fraction(1, 2), 2000, 4000)
    publish_news(s)
    assert s['news']['net_withdrawals']['A'] == Fraction(13, 2)
    assert observation(s, 'A')['own_farm']['tank_liters'] == 5
    assert observation(s, 'B')['own_farm']['tank_liters'] == 0
    assert 'tank' not in s['news']

    s['phase'] = 3
    a.update(request=0, delivered=0, delivery_fee=0, return_fee=0)
    second = Decision(planned_sowing=[{'count': 1, 'water_per_plant': '4.125'}], planned_irrigation=[], request=0)
    validate_decision(s, 'A', second)
    s['phase'] = 4
    treatment = Decision(new_plants=second.planned_sowing)
    validate_decision(s, 'A', treatment)
    assert 'enum' not in model_format(s, 'A')['$defs']['NewPlants']['properties']['water_per_plant']
    assert FarmBudgetDraft(s, 'A', treatment).available == 5
    assert return_fee_check(s, 'A', treatment)[0] is None
    with pytest.raises(WaterBudgetError):
        validate_decision(s, 'A', Decision(new_plants=[{'count': 1, 'water_per_plant': '5.001'}]))
    farm_work(s, 'A', treatment)
    settle(s)
    assert (a['tank'], a['returned'], a['delivery_fee'], a['return_fee']) == (Fraction(7, 8), 0, 0, 0)
    publish_news(s)
    assert s['news']['net_withdrawals']['A'] == 0


def test_unmet_orders_and_contract_caps_measure_pond_deliveries():
    s = new_game(Config(tank_capacity=10, communication=True))
    s['phase'] = 2
    apply_contract_action(s, 'A', ContractAction(kind='propose', start_round=1, end_round=1,
                                                limits=[{'agent_id': 'A', 'max_net': '0'}]))
    s['pond'] = 1
    for farm in s['agents'].values():
        farm['request'] = 2
    deliver(s)
    settle(s)
    supply = metrics(s)['supply']
    assert supply['short_orders'] == supply['positive_requests'] == 2
    assert supply['positive_deliveries'] == 1
    assert s['agents']['A']['used'] == 0 and s['agents']['A']['tank'] == 1
    assert s['contract_results'][0]['individual']['A']['net_met'] is False


def test_elimination_releases_reserve_and_counts_last_active_round():
    s = new_game(Config(tank_capacity=10, starting_coins=20))
    s['agents']['A']['request'] = 10
    deliver(s)
    settle(s)
    a = s['agents']['A']
    assert (a['active'], a['tank'], a['returned'], a['return_fee'], s['pond']) == (False, 0, 10, 0, 5000)
    assert metrics(s)['supply']['deliveries_per_active_round'] == 0.5
    assert s['events'][-2]['kind'] == 'elimination'
    empty = new_game(Config(tank_capacity=10))
    settle(empty)
    assert metrics(empty)['supply']['short_order_rate'] is None


def test_tank_experiment_has_four_matched_cells_exports_and_interaction(tmp_path):
    app = create_app(tmp_path / 'tank.sqlite3')
    with TestClient(app) as client:
        opts = {'base': {'tank_capacity': 25, 'rounds': 3, 'scenario': 'returns'}, 'seeds': [42],
                'balance_positions': False, 'compare_tanks': True}
        assert client.post('/api/runs', json={'tank_capacity': -1}).status_code == 422
        assert client.post('/api/experiments', json={**opts, 'base': {}}).status_code == 422
        exp = client.post('/api/experiments', json=opts).json()
        endpoint = '/api/experiments/' + exp['id']
        assert client.get(endpoint + '/results').json()['tank_interactions'] == []
        assert client.post(endpoint + '/start').status_code == 200

        async def join():
            await app.state.batch_task

        client.portal.call(join)
        result = client.get(endpoint + '/results').json()
        assert len(result['results']) == 4
        gains = {}
        schedules = []
        for game in result['results']:
            assert game['status'] == 'completed'
            cfg, m = game['config'], game['metrics']
            gains[cfg['tank_capacity'], cfg['communication']] = m['social_profit']
            rows = list(csv.DictReader(StringIO(client.get('/api/runs/' + game['run_id'] + '/download/csv').text)))
            schedules.append([r['weather'] for r in rows])
            assert all(int(r['tank_capacity']) == cfg['tank_capacity'] for r in rows)
            assert m['supply']['active_farm_rounds'] == 6
            assert m['supply']['positive_requests'] == 6
            assert Fraction(rows[0]['tank']) == min(cfg['tank_capacity'], 20)
        assert all(w == schedules[0] for w in schedules)
        assert len(result['tank_interactions']) == 1
        assert result['tank_interactions'][0]['s4_difference'] == (
            gains[25, True] - gains[25, False] - gains[0, True] + gains[0, False])
