import sand3d as s3d

KNOB_HEIGHT = 15.0
OUTER_RADIUS = 20.0
GRUB_DIAMETER = 4.0
CHAMFER_DIST = 0.8
NOTCH_WIDTH = 5.0

profile = s3d.spline([
    (NOTCH_WIDTH / 2, 0),
    (OUTER_RADIUS * 0.6, OUTER_RADIUS * 0.9),
    (OUTER_RADIUS * 0.8, OUTER_RADIUS * 0.5),
    (OUTER_RADIUS, 0),
    (OUTER_RADIUS * 0.8, -OUTER_RADIUS * 0.5),
    (OUTER_RADIUS * 0.6, -OUTER_RADIUS * 0.9),
    (0, -OUTER_RADIUS),
    (-OUTER_RADIUS * 0.6, -OUTER_RADIUS * 0.9),
    (-OUTER_RADIUS * 0.8, -OUTER_RADIUS * 0.5),
    (-OUTER_RADIUS, 0),
    (-OUTER_RADIUS * 0.8, OUTER_RADIUS * 0.5),
    (-OUTER_RADIUS * 0.6, OUTER_RADIUS * 0.9),
    (0, OUTER_RADIUS),
    (-NOTCH_WIDTH / 2, 0),
    (NOTCH_WIDTH / 2, 0),
], closed=True)
knob = s3d.extrude("Knob", profile, KNOB_HEIGHT)
s3d.chamfer(knob, CHAMFER_DIST, edges="top")
s3d.hole(knob, GRUB_DIAMETER)