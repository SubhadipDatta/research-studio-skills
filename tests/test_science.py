"""Small independent checks of the numerical examples in the workflows."""
import math
from statistics import mean
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class TeachingExamples(unittest.TestCase):
    def test_trigonometry_and_derivative(self):
        roots = [k*math.pi/12 for k in (1, 5, 13, 17)]
        for x in roots:
            self.assertAlmostEqual(math.sin(2*x), 0.5)
            h = 1e-5
            central = (math.sin(2*(x+h))-math.sin(2*(x-h)))/(2*h)
            self.assertAlmostEqual(central, 2*math.cos(2*x))

    def test_damping_balance(self):
        m, k, x, v = 2, 4, 3, -2
        for c in (0, 0.3, 2):
            acceleration = -(c*v+k*x)/m
            self.assertAlmostEqual(m*v*acceleration+k*x*v, -c*v*v)

    def test_orbit_and_stellar_speed(self):
        mu, radius = 1, 4
        speed = math.sqrt(mu/radius)
        self.assertAlmostEqual(2*math.pi*radius/speed, 2*math.pi*math.sqrt(radius**3/mu))
        self.assertAlmostEqual(speed**2/2-mu/radius, -mu/(2*radius))
        km_per_au = 149597870.7
        self.assertAlmostEqual(0.1*10*km_per_au/(365.25*86400), 4.74047, places=5)

    def test_beam(self):
        for a in (0, 2, 4, 8):
            left, right = 12*(1-a/8), 12*a/8
            self.assertAlmostEqual(left+right, 12)
            self.assertAlmostEqual(right*8, 12*a)
            self.assertAlmostEqual(left*8, 12*(8-a))

    def test_bell_state_and_phase_control(self):
        def x_probabilities(vector):
            return [abs(sum(x*(-1)**((i & j).bit_count()) for i,x in enumerate(vector))/2)**2
                    for j in range(4)]
        h = 1/math.sqrt(2)
        for sign, expected in [(1,[.5,0,0,.5]), (-1,[0,.5,.5,0])]:
            probs = x_probabilities([h,0,0,h*sign])
            for p, q in zip(probs, expected):
                self.assertAlmostEqual(p, q)
        a,b = x_probabilities([1,0,0,0]), x_probabilities([0,0,0,1])
        self.assertEqual([(p+q)/2 for p,q in zip(a,b)], [.25]*4)

    def test_independent_units_and_weighting(self):
        sites=[[10],[20,20,20]]
        self.assertEqual(mean(map(mean,sites)),15)
        self.assertEqual(mean(v for site in sites for v in site),17.5)
        donor_ids = [i for i in range(12) for _ in range(100)]
        self.assertEqual((len(donor_ids),len(set(donor_ids))), (1200,12))

    def test_source_criticism_fixture(self):
        # Transcription and reprint of one fictional diary are dependent.
        evidence = [(1900,1910,"diary"), (1900,1920,"diary")]
        self.assertEqual(len({source for _,_,source in evidence}),1)
        self.assertTrue(all(creation>event for event,creation,_ in evidence))
        text=(ROOT/"skills/humanities-research/SKILL.md").read_text(encoding="utf8")
        self.assertTrue(all(str(year) in text for year in (1900,1910,1920)))
