import sand3d as s3d

OVERALL_WIDTH = 80.0
OVERALL_HEIGHT = 30.0
EXTRUDE_THICKNESS = 8.0
WALL_THICKNESS = 2.0
GAP_WIDTH = 4.0
RIB_COUNT = 4
RIB_DEPTH = WALL_THICKNESS * 1.2
RIB_MARGIN = 5.0
ENTRY_FILLET_RADIUS = 1.5
ARM_WIDTH = (OVERALL_WIDTH - GAP_WIDTH) / 2.0
RIB_SPACING = (OVERALL_HEIGHT - 2 * RIB_MARGIN) / (RIB_COUNT - 1)

left = s3d.extrude("Left_Arm", s3d.poly([(-2, -15), (-38.5, -15), (-40, -13.5), (-40, 13.5), (-38.5, 15), (-2, 15)]), EXTRUDE_THICKNESS)
right = s3d.transform(s3d.copy(left), mirror="x")
body = s3d.join(left, right)
ribs = s3d.at(s3d.extrude("Rib", s3d.rect(GAP_WIDTH, RIB_DEPTH), EXTRUDE_THICKNESS), on=s3d.grid(1, RIB_COUNT, 0, RIB_SPACING))
s3d.join(body, ribs)