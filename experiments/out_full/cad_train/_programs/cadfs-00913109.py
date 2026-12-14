import sand3d as s3d

HALF_WIDTH = 27.15
SIDE_HALF_LENGTH = 44.15
END_HOLE_X = 21.5
END_HOLE_Y = 44.15
END_HOLE_RADIUS = 3.15
PLATE_THICKNESS = 2.0
MOUNT_X = 15.25
MOUNT_Y_TOP = 34.11
MOUNT_Y_LOWER = 3.61
MOUNT_RADIUS = 1.5
LARGE_WINDOW_HALF_WIDTH = 15.0
LARGE_WINDOW_HALF_HEIGHT = 6.5
LARGE_WINDOW_Y = 22.11
SMALL_HOLE_WIDTH = 5.0
SMALL_HOLE_HEIGHT = 2.5
RAIL_SLOT_OUTER_X = 24.65
RAIL_SLOT_INNER_X = 22.65
RAIL_SLOT_HALF_LENGTH = 34.0
RAIL_SLOT_RADIUS = 1.0

# The plate outline follows the measured outer boundary; corner rounding approximates the sketch's tangent shoulders.
plate = s3d.extrude("Plate", s3d.poly([(-HALF_WIDTH, -SIDE_HALF_LENGTH), (-HALF_WIDTH, SIDE_HALF_LENGTH), (-19.65, 49.49), (19.65, 49.49), (HALF_WIDTH, SIDE_HALF_LENGTH), (HALF_WIDTH, -SIDE_HALF_LENGTH), (19.65, -49.49), (-19.65, -49.49)], fillet=4), PLATE_THICKNESS)
s3d.hole(plate, 2 * END_HOLE_RADIUS, on=[s3d.Frame((x, y, 0)) for x in (-END_HOLE_X, END_HOLE_X) for y in (-END_HOLE_Y, END_HOLE_Y)])
s3d.hole(plate, 2 * MOUNT_RADIUS, on=[s3d.Frame((x, y, 0)) for x in (-MOUNT_X, MOUNT_X) for y in (MOUNT_Y_TOP, MOUNT_Y_LOWER)])
window_tool = s3d.extrude("WindowTool", s3d.rect(2 * LARGE_WINDOW_HALF_WIDTH, 2 * LARGE_WINDOW_HALF_HEIGHT), PLATE_THICKNESS + 2, both=True)
s3d.cut(plate, s3d.at(window_tool, on=s3d.grid(1, 2, 0, 2 * LARGE_WINDOW_Y)))
# These eight rectangular apertures are the individual measured locations of the source sketch.
small_opening_centres = [(-12.88, -5.60), (7.69, -5.60), (-6.78, 36.90), (6.78, 36.90), (-12.88, -38.91), (7.69, -38.91), (-6.78, 7.32), (6.78, 7.32)]
small_tool = s3d.extrude("SmallOpeningTool", s3d.rect(SMALL_HOLE_WIDTH, SMALL_HOLE_HEIGHT), PLATE_THICKNESS + 2, both=True)
s3d.cut(plate, s3d.at(small_tool, on=[s3d.Frame((x, y, 0)) for x, y in small_opening_centres]))
rail_tool = s3d.extrude("RailSlotTool", s3d.slot(2 * RAIL_SLOT_HALF_LENGTH + 2 * RAIL_SLOT_RADIUS, 4 * RAIL_SLOT_RADIUS), PLATE_THICKNESS + 2, both=True)
s3d.cut(plate, s3d.at(rail_tool, x=(RAIL_SLOT_INNER_X + RAIL_SLOT_OUTER_X) / 2, ry=90), s3d.at(s3d.copy(rail_tool), x=-(RAIL_SLOT_INNER_X + RAIL_SLOT_OUTER_X) / 2, ry=90))
s3d.chamfer(plate, 0.6, angle=30)