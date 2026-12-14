import sand3d as s3d
ARM_LENGTH = 70.0
ARM_THICKNESS = 12.0
LEG_HEIGHT = 40.0
LEG_WIDTH = 12.0
THICKNESS_Z = 8.0
HOLE_DIA = 5.0
COUNTERBORE_DIA = 10.0
COUNTERBORE_DEPTH = 5.0
RELIEF_RADIUS = 14.0
RELIEF_DEPTH = 4.0
MOUNT_HOLE_DIA = 4.0
RIB_WIDTH = 6.0
RIB_LENGTH = 30.0
RIB_HEIGHT = 3.0
CHAMFER_DISTANCE = 0.8

base = s3d.extrude("Bracket", s3d.poly([(-35, -20), (35, -20), (35, -8), (-23, -8), (-23, 20), (-35, 20)]), THICKNESS_Z)
rib_profile = s3d.rect(RIB_WIDTH, RIB_LENGTH)
rib1 = s3d.at(s3d.extrude("Rib", rib_profile, RIB_HEIGHT), x=-14, y=-14)
rib2 = s3d.at(s3d.extrude("Rib", rib_profile, RIB_HEIGHT), x=17.5, y=-14)
s3d.join(base, rib1, rib2)
s3d.hole(base, HOLE_DIA, on=(7, -14), cbore=(COUNTERBORE_DIA, COUNTERBORE_DEPTH))
s3d.hole(base, RELIEF_RADIUS * 2, on=(7, -14), depth=RELIEF_DEPTH)
s3d.hole(base, MOUNT_HOLE_DIA, on=[(-29, -8), (-29, 8)])
s3d.chamfer(base, CHAMFER_DISTANCE)