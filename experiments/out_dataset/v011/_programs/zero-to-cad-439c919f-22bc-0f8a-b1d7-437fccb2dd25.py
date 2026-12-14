import sand3d as s3d
import math

BASE_RADIUS = 30.0
BASE_HEIGHT = 10.0
RIB_HEIGHT = 4.0
RIB_WIDTH_ANGLE = math.radians(30)
RIB_OUTER_RADIUS = 38.0
NUM_TEETH = 20
TOOTH_DEPTH = 6.0
PITCH_ANGLE = 2 * math.pi / NUM_TEETH
TOOTH_WIDTH_ANGLE = PITCH_ANGLE * 0.6
BASE_TOOTH_WIDTH = 2 * BASE_RADIUS * math.tan(TOOTH_WIDTH_ANGLE / 2)
CENTER_HOLE_DIA = 10.0
CHAMFER_SIZE = 0.5

result = s3d.cylinder("Base", BASE_RADIUS * 2, BASE_HEIGHT)
s3d.hole(result, CENTER_HOLE_DIA)
rib_profile = s3d.poly([s3d.arc((0, 0), RIB_OUTER_RADIUS, -15, 15), (BASE_RADIUS * math.cos(math.radians(15)), BASE_RADIUS * math.sin(math.radians(15))), s3d.arc((0, 0), BASE_RADIUS, 15, -15)])
rib = s3d.extrude("Rib", rib_profile, RIB_HEIGHT)
s3d.join(result, rib)
tooth_profile = s3d.poly([(BASE_RADIUS, 0), (BASE_RADIUS + TOOTH_DEPTH, -BASE_TOOTH_WIDTH / 2), (BASE_RADIUS + TOOTH_DEPTH, BASE_TOOTH_WIDTH / 2)])
tooth = s3d.extrude("Tooth cutter", tooth_profile, BASE_HEIGHT + RIB_HEIGHT)
s3d.cut(result, s3d.at(tooth, on=s3d.ring(NUM_TEETH, 0, start=0)))
s3d.chamfer(result, CHAMFER_SIZE, edges="top")