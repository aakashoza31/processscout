import sand3d as s3d

OVERALL_WIDTH = 80
OVERALL_HEIGHT = 40
WALL_THICKNESS = 5
BASE_THICKNESS = 5
CHANNEL_DEPTH = 60
TOP_FILLET_RADIUS = 2
COUNTERBORE_DIAMETER = 8
COUNTERBORE_DEPTH = 5
MOUNTING_HOLE_DIAMETER = 5
MOUNTING_HOLE_DEPTH = 60
RIB_WIDTH = 6
RIB_HEIGHT = 8
RIB_SPACING = 12

outer = s3d.extrude("channel", s3d.rect(OVERALL_WIDTH, OVERALL_HEIGHT, r=TOP_FILLET_RADIUS), CHANNEL_DEPTH)
inner_width = OVERALL_WIDTH - 2 * WALL_THICKNESS
inner_height = OVERALL_HEIGHT - WALL_THICKNESS - BASE_THICKNESS
cavity = s3d.at(s3d.extrude("cavity", s3d.rect(inner_width, inner_height, r=TOP_FILLET_RADIUS), CHANNEL_DEPTH), z=BASE_THICKNESS)
s3d.cut(outer, cavity)

hole_center_z = BASE_THICKNESS + 10
end_frame = s3d.Frame((OVERALL_WIDTH / 2, 0, hole_center_z), normal=(1, 0, 0))
s3d.hole(outer, MOUNTING_HOLE_DIAMETER, on=end_frame, depth=MOUNTING_HOLE_DEPTH, cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))

opposite_frames = [s3d.Frame((-OVERALL_WIDTH / 2, 0, CHANNEL_DEPTH / 2 - OVERALL_HEIGHT / 2 + 12), normal=(-1, 0, 0)), s3d.Frame((-OVERALL_WIDTH / 2, 0, CHANNEL_DEPTH / 2 + OVERALL_HEIGHT / 2 - 12), normal=(-1, 0, 0))]
s3d.hole(outer, MOUNTING_HOLE_DIAMETER, on=opposite_frames, depth=WALL_THICKNESS)

rib_count = int((OVERALL_WIDTH - 2 * WALL_THICKNESS) // RIB_SPACING)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, WALL_THICKNESS), on=s3d.grid(rib_count, 1, RIB_SPACING), z=0)
s3d.join(outer, ribs)