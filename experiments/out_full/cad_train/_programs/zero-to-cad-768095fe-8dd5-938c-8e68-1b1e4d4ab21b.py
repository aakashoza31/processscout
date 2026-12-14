import sand3d as s3d
PLATE_WIDTH = 80.0
PLATE_HEIGHT = 60.0
PLATE_THICKNESS = 5.0
RELIEF_RADIUS = 15.0
RELIEF_OFFSET_X = -20.0
HOLE_DIAMETER = 8.0
HOLE_CLEARANCE = 1.0
HOLE_SPACING = 20.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 12.0
CHAMFER_SIZE = 1.0

plate = s3d.box("plate", PLATE_WIDTH, PLATE_THICKNESS, PLATE_HEIGHT)
s3d.hole(plate, RELIEF_RADIUS * 2, on=s3d.Frame((RELIEF_OFFSET_X, 0, PLATE_HEIGHT / 2), normal=(0, 1, 0)))
hole_frames = [s3d.Frame((0, 0, PLATE_HEIGHT - HOLE_SPACING), normal=(0, 1, 0)), s3d.Frame((-HOLE_SPACING / 2, 0, HOLE_SPACING), normal=(0, 1, 0)), s3d.Frame((HOLE_SPACING / 2, 0, HOLE_SPACING), normal=(0, 1, 0))]
s3d.hole(plate, HOLE_DIAMETER + 2 * HOLE_CLEARANCE, on=hole_frames, cbore=(HOLE_DIAMETER + 2 * HOLE_CLEARANCE, 2.0))
rib_profile = s3d.poly([(-RIB_THICKNESS / 2, -RIB_HEIGHT / 2), (RIB_THICKNESS / 2, -RIB_HEIGHT / 2), (0, RIB_HEIGHT / 2)])
rib_tool = s3d.extrude("rib", rib_profile, RIB_THICKNESS, on=s3d.Frame((0, -PLATE_THICKNESS / 2, PLATE_HEIGHT / 2), normal=(0, -1, 0), up=(0, 0, 1)))
ribs = s3d.at(rib_tool, on=[s3d.Frame((-PLATE_WIDTH / 4, -PLATE_THICKNESS / 2, PLATE_HEIGHT / 2), normal=(0, -1, 0), up=(0, 0, 1)), s3d.Frame((PLATE_WIDTH / 4, -PLATE_THICKNESS / 2, PLATE_HEIGHT / 2), normal=(0, -1, 0), up=(0, 0, 1))])
s3d.join(plate, ribs)
s3d.chamfer(plate, CHAMFER_SIZE, edges="side")