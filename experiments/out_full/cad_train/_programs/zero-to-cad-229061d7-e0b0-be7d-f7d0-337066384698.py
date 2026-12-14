import sand3d as s3d
import math

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 30.0
COLLAR_THICKNESS = 15.0
BOSS_DIAMETER = 50.0
BOSS_HEIGHT = 8.0
SET_SCREW_DIAMETER = 5.0
COUNTERSINK_ANGLE = 82.0
COUNTERSINK_DIAMETER = SET_SCREW_DIAMETER * 2.5
CHAMFER_DISTANCE = 1.0

collar = s3d.revolve("Collar", [
    (INNER_DIAMETER / 2 + CHAMFER_DISTANCE, 0),
    (OUTER_DIAMETER / 2 - CHAMFER_DISTANCE, 0),
    (OUTER_DIAMETER / 2, CHAMFER_DISTANCE),
    (OUTER_DIAMETER / 2, COLLAR_THICKNESS),
    (BOSS_DIAMETER / 2, COLLAR_THICKNESS),
    (BOSS_DIAMETER / 2, COLLAR_THICKNESS + BOSS_HEIGHT - CHAMFER_DISTANCE),
    (BOSS_DIAMETER / 2 - CHAMFER_DISTANCE, COLLAR_THICKNESS + BOSS_HEIGHT),
    (INNER_DIAMETER / 2 + CHAMFER_DISTANCE, COLLAR_THICKNESS + BOSS_HEIGHT),
    (INNER_DIAMETER / 2, COLLAR_THICKNESS + BOSS_HEIGHT - CHAMFER_DISTANCE),
    (INNER_DIAMETER / 2, CHAMFER_DISTANCE),
])

wall_thickness = (OUTER_DIAMETER - INNER_DIAMETER) / 2
hole_radial_offset = OUTER_DIAMETER / 2 - wall_thickness / 2
countersink_depth = (COUNTERSINK_DIAMETER - SET_SCREW_DIAMETER) / (2 * math.tan(math.radians(COUNTERSINK_ANGLE) / 2))
radial_holes = s3d.ring(3, hole_radial_offset, angle=360)
cutters = s3d.at(s3d.cylinder("radial hole cutter", SET_SCREW_DIAMETER, wall_thickness + 2 * CHAMFER_DISTANCE), on=radial_holes, z=COLLAR_THICKNESS / 2, ry=90)
collar = s3d.cut(collar, cutters)

sink_frames = s3d.ring(3, OUTER_DIAMETER / 2 - countersink_depth / 2, angle=360)
sinks = s3d.at(s3d.cone("countersink cutter", COUNTERSINK_DIAMETER, countersink_depth, d2=SET_SCREW_DIAMETER), on=sink_frames, z=COLLAR_THICKNESS / 2, ry=90)
collar = s3d.cut(collar, sinks)