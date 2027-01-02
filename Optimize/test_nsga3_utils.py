import unittest
from unittest.mock import patch

import nsga3_utils


class GenerateOffspringTests(unittest.TestCase):
    def test_time_bound_uses_latest_xld_parent_endpoint(self):
        smx_plans = [{'t': [0, 100], 'q': []} for _ in range(4)]
        xld_plans = [
            {'t': [0, endpoint], 'q': []}
            for endpoint in (1000, 2300, 1500, 2000)
        ]
        config = {'mu': 20, 'mutation_rate': 0.1}

        with patch.object(nsga3_utils, 'crossover', side_effect=lambda *args: args[0]) as crossover:
            with patch.object(nsga3_utils, 'mutate_plan', side_effect=lambda *args: args[0]) as mutate:
                nsga3_utils.generate_offspring(smx_plans, xld_plans, [0] * 4, config)

        self.assertEqual(len(crossover.call_args_list), 8)
        self.assertEqual(len(mutate.call_args_list), 8)
        for call in crossover.call_args_list:
            self.assertEqual(call.args[3], 2300 + 7 * 24)
        for call in mutate.call_args_list:
            self.assertEqual(call.args[3], 2300 + 7 * 24)


if __name__ == '__main__':
    unittest.main()
