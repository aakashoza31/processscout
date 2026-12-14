import sand3d as s3d

PLATE_RADIUS = 40.0
PLATE_THICKNESS = 5.0
FLANGE_WIDTH = 15.0
FLANGE_THICKNESS = 3.0
HUB_RADIUS = 10.0
HOLE_DIAMETER = 5.0
HOLE_PITCH_RADIUS = 30.0
HOLE_COUNT = 6
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0
RIB_THICKNESS = 2.0
CHAMFER_DIST = 0.8

plate = s3d.cylinder("ParametricSolid", PLATE_RADIUS * 2, PLATE_THICKNESS)
rib_profile = s3d.poly([(-RIB_WIDTH / 2 + CHAMFER_DIST, -PLATE_RADIUS), (RIB_WIDTH / 2 - CHAMFER_DIST, -PLATE_RADIUS), (RIB_WIDTH / 2, -PLATE_RADIUS + CHAMFER_DIST), (RIB_WIDTH / 2, PLATE_RADIUS - CHAMFER_DIST), (RIB_WIDTH / 2 - CHAMFER_DIST, PLATE_RADIUS), (-RIB_WIDTH / 2 + CHAMFER_DIST, PLATE_RADIUS), (-RIB_WIDTH / 2, PLATE_RADIUS - CHAMFER_DIST), (-RIB_WIDTH / 2, -PLATE_RADIUS + CHAMFER_DIST)])
ribs = s3d.at(s3d.extrude("Rib", rib_profile, RIB_HEIGHT), x=PLATE_RADIUS / 2, z=PLATE_THICKNESS)
ribs_other = s3d.at(s3d.extrude("Rib opposite", rib_profile, RIB_HEIGHT), x=-PLATE_RADIUS / 2, z=PLATE_THICKNESS)
ribs_y = s3d.at(s3d.extrude("Rib y", rib_profile, RIB_HEIGHT), x=0, y=PLATE_RADIUS / 2, rz=90, z=PLATE_THICKNESS)
ribs_y_other = s3d.at(s3d.extrude("Rib y opposite", rib_profile, RIB_HEIGHT), x=0, y=-PLATE_RADIUS / 2, rz=90, z=PLATE_THICKNESS)
s3d.join(plate, ribs, ribs_other, ribs_y, ribs_y_other)
flange_outer = s3d.at(s3d.cylinder("Flange outer", (PLATE_RADIUS + FLANGE_WIDTH) * 2, FLANGE_THICKNESS), z=PLATE_THICKNESS + RIB_HEIGHT)
flange_inner = s3d.at(s3d.cylinder("Flange inner", PLATE_RADIUS * 2, FLANGE_THICKNESS + 0.002), z=PLATE_THICKNESS + RIB_HEIGHT - 0.001)
s3d.cut(flange_outer, flange_inner)
s3d.join(plate, flange_outer)
s3d.hole(plate, HUB_RADIUS * 2)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, HOLE_PITCH_RADIUS))