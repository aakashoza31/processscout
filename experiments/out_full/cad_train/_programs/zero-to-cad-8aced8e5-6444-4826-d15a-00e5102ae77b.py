import sand3d as s3d

RUNNER_LENGTH = 100.0
RUNNER_HEIGHT = 15.0
RUNNER_BASE = 30.0
RUNNER_TIP = 10.0
NOTCH_WIDTH = 5.0
NOTCH_DEPTH = 2.0
HOLE_DIAMETER = 4.0
CORNER_FILLET = 0.8

runner = s3d.extrude("Runner", s3d.poly([(-RUNNER_BASE / 2, 0), (RUNNER_BASE / 2, 0), (RUNNER_TIP / 2, RUNNER_HEIGHT), (-RUNNER_TIP / 2, RUNNER_HEIGHT)]), RUNNER_LENGTH, both=True)
runner = s3d.at(runner, rx=90)
s3d.fillet(runner, CORNER_FILLET, edges="side")
s3d.pocket(runner, s3d.rect(NOTCH_WIDTH, NOTCH_DEPTH), depth=NOTCH_DEPTH + 1, on=runner.face("bottom"))
s3d.hole(runner, HOLE_DIAMETER, on=[(0, -RUNNER_LENGTH / 4), (0, 0), (0, RUNNER_LENGTH / 4)])