import sand3d as s3d

BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 40.0
BRACKET_THICKNESS = 6.0
SPINE_WIDTH = 8.0
SPINE_HEIGHT = 30.0
RIB_COUNT = 4
RIB_THICKNESS = 4.0
RIB_PROTRUDE = 4.0
RIB_INTERSECT = 2.0
EYELET_HOLE_DIAMETER = 10.0
EYELET_OFFSET_FROM_SPINE_FRONT = 5.0
MOUNT_HOLE_DIAMETER = 8.0
MOUNT_HOLE_SPACING = 30.0
CHAMFER_DISTANCE = 0.5

spine_center_x = BRACKET_LENGTH / 2 - SPINE_WIDTH / 2
spine_center_y = -BRACKET_WIDTH / 2 + SPINE_WIDTH / 2 + BRACKET_WIDTH / 20
spine_front_y = spine_center_y - SPINE_WIDTH / 2
rib_spacing = (SPINE_HEIGHT - (RIB_COUNT + 1) * RIB_THICKNESS) / (RIB_COUNT + 1)
total_y = RIB_PROTRUDE + RIB_INTERSECT
rib_center_y = spine_front_y - (RIB_PROTRUDE - RIB_INTERSECT) / 2

result = s3d.at(s3d.box("Bracket", BRACKET_LENGTH, BRACKET_WIDTH, BRACKET_THICKNESS), y=BRACKET_WIDTH / 20)
spine = s3d.at(s3d.box("Spine", SPINE_WIDTH, BRACKET_THICKNESS, SPINE_HEIGHT), x=spine_center_x, y=spine_center_y)
s3d.join(result, spine)
ribs = [
    s3d.at(s3d.box("Rib", BRACKET_THICKNESS, total_y, RIB_THICKNESS), x=spine_center_x, y=rib_center_y, z=rib_spacing),
    s3d.at(s3d.box("Rib", BRACKET_THICKNESS, total_y, RIB_THICKNESS), x=spine_center_x, y=rib_center_y, z=2 * rib_spacing + RIB_THICKNESS),
    s3d.at(s3d.box("Rib", BRACKET_THICKNESS, total_y, RIB_THICKNESS), x=spine_center_x, y=rib_center_y, z=3 * rib_spacing + 2 * RIB_THICKNESS),
    s3d.at(s3d.box("Rib", BRACKET_THICKNESS, total_y, RIB_THICKNESS), x=spine_center_x, y=rib_center_y, z=4 * rib_spacing + 3 * RIB_THICKNESS),
]
s3d.join(result, ribs)
s3d.hole(result, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING).move(y=BRACKET_WIDTH / 20))
s3d.chamfer(result, CHAMFER_DISTANCE, angle=25)
