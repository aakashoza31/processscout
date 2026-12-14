import sand3d as s3d
import math
OUTER_RADIUS = 30
HULL_LENGTH = 80
WALL_THICKNESS = 5
INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS
VIEWPORT_RADIUS = 10
VIEWPORT_CENTER_Z = HULL_LENGTH / 2
RIB_THICKNESS = 5
RIB_HEIGHT = 12
CHAMFER_SIZE = 2
MOUNT_HOLE_RADIUS = 3
MOUNT_HOLE_SPACING = 20
hull = s3d.cylinder("Hull", OUTER_RADIUS * 2, HULL_LENGTH)
cavity = s3d.at(s3d.cylinder("Inner cavity", INNER_RADIUS * 2, HULL_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(hull, cavity)
rib = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_HEIGHT, HULL_LENGTH), x=INNER_RADIUS - RIB_THICKNESS / 2)
s3d.join(hull, rib)
viewport_tool = s3d.at(s3d.cylinder("Viewport cutter", VIEWPORT_RADIUS * 2, HULL_LENGTH * 1.2), x=OUTER_RADIUS - WALL_THICKNESS / 2, z=VIEWPORT_CENTER_Z)
s3d.cut(hull, viewport_tool, s3d.transform(s3d.copy(viewport_tool), mirror="x"))
s3d.hole(hull, MOUNT_HOLE_RADIUS * 2, on=[s3d.Frame((0, MOUNT_HOLE_SPACING / 2, 0)), s3d.Frame((0, -MOUNT_HOLE_SPACING / 2, 0)), s3d.Frame((0, MOUNT_HOLE_SPACING / 2, HULL_LENGTH - WALL_THICKNESS)), s3d.Frame((0, -MOUNT_HOLE_SPACING / 2, HULL_LENGTH - WALL_THICKNESS))], depth=WALL_THICKNESS)
s3d.chamfer(hull, CHAMFER_SIZE, edges="side", angle=1)