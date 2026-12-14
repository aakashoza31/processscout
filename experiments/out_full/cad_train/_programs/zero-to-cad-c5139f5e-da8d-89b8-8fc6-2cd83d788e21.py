import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_DEPTH = 50.0
OUTER_HEIGHT = 20.0
WALL_THICKNESS = 1.5
BOTTOM_THICKNESS = 2.5
CORNER_FILLET = 2.5
VENT_HOLE_DIA = 4.0
MOUNT_HOLE_DIA = 2.0
MOUNT_HOLE_OFFSET = 5.0
CHAMFER_DIST = 0.5
CENTRAL_PROTRUSION_RADIUS = OUTER_WIDTH / 6.0

body = s3d.box("Enclosure", OUTER_WIDTH, OUTER_DEPTH, OUTER_HEIGHT)
s3d.fillet(body, CORNER_FILLET, edges="side")
cavity = s3d.box("Interior cavity", OUTER_WIDTH - 2 * WALL_THICKNESS, OUTER_DEPTH - 2 * WALL_THICKNESS, OUTER_HEIGHT + WALL_THICKNESS - BOTTOM_THICKNESS)
cavity = s3d.at(cavity, z=BOTTOM_THICKNESS)
s3d.fillet(cavity, CORNER_FILLET - WALL_THICKNESS, edges="side")
s3d.cut(body, cavity)
s3d.chamfer(body, CHAMFER_DIST, angle=45)

boss = s3d.cylinder("Central protrusion", 2 * CENTRAL_PROTRUSION_RADIUS, OUTER_HEIGHT * 0.6 - BOTTOM_THICKNESS)
boss = s3d.at(boss, x=0, y=0, z=BOTTOM_THICKNESS)
s3d.join(body, boss)

side_holes = s3d.cylinder("Vent tool", VENT_HOLE_DIA, WALL_THICKNESS + 2 * WALL_THICKNESS)
side_frames = [s3d.Frame((x, y, z), normal=(1, 0, 0)) for x, y, z in [(-OUTER_WIDTH / 2, OUTER_DEPTH / 4, OUTER_HEIGHT / 3), (-OUTER_WIDTH / 2, OUTER_DEPTH / 4, 2 * OUTER_HEIGHT / 3), (OUTER_WIDTH / 2, -OUTER_DEPTH / 4, OUTER_HEIGHT / 3), (OUTER_WIDTH / 2, -OUTER_DEPTH / 4, 2 * OUTER_HEIGHT / 3)]]
side_holes = s3d.at(side_holes, on=side_frames)
s3d.cut(body, side_holes)

mount_x = OUTER_WIDTH / 2 - MOUNT_HOLE_OFFSET
mount_y = OUTER_DEPTH / 2 - MOUNT_HOLE_OFFSET
s3d.hole(body, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, 2 * mount_x, 2 * mount_y))