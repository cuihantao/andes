"""Tests for the ESST3A exciter model."""

import unittest

import numpy as np

import andes
from andes.utils.paths import get_case


class TestESST3A(unittest.TestCase):
    """Check that the supply voltage limit remains active at initialization."""

    def test_init_vb_at_limit(self):
        ss = andes.load(get_case('ieee14/ieee14_pvd1.json'),
                        no_output=True, default_config=True)
        exc = ss.ESST3A
        exc.set('VBMAX', 'ESST3A_2', 2.0, base='device')

        ss.PFlow.run()
        ss.TDS.init()

        self.assertTrue(ss.TDS.test_ok)
        uid = exc.idx2uid('ESST3A_2')
        self.assertGreater(exc.VB_x.v[uid], 2.0)
        np.testing.assert_allclose(exc.VBMAX.v[uid], 2.0)
        np.testing.assert_allclose(exc.VB_y.v[uid], 2.0)
