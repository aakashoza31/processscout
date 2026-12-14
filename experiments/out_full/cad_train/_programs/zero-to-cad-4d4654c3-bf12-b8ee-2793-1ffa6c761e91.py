import sand3d as s3d
import math

PANEL_WIDTH = 80.0
PANEL_HEIGHT = 60.0
PANEL_THICKNESS = 8.0
BORDER_CHAMFER = 2.0
LATCH_WIDTH = 20.0
LATCH_HEIGHT = 10.0
LATCH_OFFSET = 5.0
HINGE_PIN_DIAMETER = 5.0
HINGE_PIN_LENGTH = PANEL_THICKNESS + 2.0
HINGE_HOLE_DIAMETER = 4.0
HINGE_HOLE_OFFSET = 10.0

arc_half_chord = LATCH_WIDTH / 2
arc_sagitta = LATCH_HEIGHT / 2
arc_radius = (arc_half_chord**2 + arc_sagitta**2) / (2 * arc_sagitta)
arc_center_y = PANEL_HEIGHT + (arc_radius - arc_sagitta)
profile = s3d.poly([
    (0, 0),
    (PANEL_WIDTH, 0),
    (PANEL_WIDTH, PANEL_HEIGHT),
    (PANEL_WIDTH / 2 + LATCH_WIDTH / 2, PANEL_HEIGHT),
    s3d.arc(center=(PANEL_WIDTH / 2, arc_center_y), r=arc_radius, start=math.degrees(math.atan2(-arc_sagitta, -arc_half_chord)), end=math.degrees(math.atan2(-arc_sagitta, arc_half_chord))),
    (PANEL_WIDTH / 2 - LATCH_WIDTH / 2, PANEL_HEIGHT),
    (0, PANEL_HEIGHT),
])
panel = s3d.extrude("Panel", profile, PANEL_THICKNESS)
s3d.chamfer(panel, BORDER_CHAMFER, edges="side", angle=28.65)
pin = s3d.at(s3d.cylinder("HingePin", HINGE_PIN_DIAMETER, HINGE_PIN_LENGTH), rx=90, x=0, y=0, z=HINGE_HOLE_OFFSET, anchor="center")
s3d.join(panel, pin)
