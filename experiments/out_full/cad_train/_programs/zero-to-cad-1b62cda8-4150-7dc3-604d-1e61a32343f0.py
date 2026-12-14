import sand3d as s3d
OVERALL_LENGTH = 80
OVERALL_WIDTH = 60
PANEL_THICKNESS = 5
WALL_THICKNESS = 1.5
HINGE_SLOT_WIDTH = 12
HINGE_SLOT_DEPTH = 8
CORNER_FILLET_RADIUS = 2
CHAMFER_DISTANCE = 0.5
RIB_HEIGHT = 2
RIB_THICKNESS = 2
RIB_SPACING = 30
HOLE_DIAMETER = 4
HOLE_MARGIN = 5

panel = s3d.box("Panel", OVERALL_LENGTH, OVERALL_WIDTH, PANEL_THICKNESS)
cavity = s3d.at(s3d.box("Enclosed cavity", OVERALL_LENGTH - 2 * WALL_THICKNESS, OVERALL_WIDTH - 2 * WALL_THICKNESS, PANEL_THICKNESS - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(panel, cavity)
slot_cutter_depth = PANEL_THICKNESS + WALL_THICKNESS
slot = s3d.at(s3d.box("Hinge slot", HINGE_SLOT_WIDTH, slot_cutter_depth, HINGE_SLOT_DEPTH), y=OVERALL_WIDTH / 2 - slot_cutter_depth / 2)
s3d.cut(panel, slot)
s3d.fillet(panel, CORNER_FILLET_RADIUS, edges="top")
s3d.chamfer(panel, CHAMFER_DISTANCE, angle=45)
num_ribs = int((OVERALL_LENGTH - 2 * WALL_THICKNESS) // RIB_SPACING)
ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_SPACING, RIB_HEIGHT), on=s3d.grid(num_ribs, 1, RIB_SPACING), z=WALL_THICKNESS)
s3d.join(panel, ribs)
hole_frames = s3d.grid(2, 2, OVERALL_LENGTH - 2 * HOLE_MARGIN, OVERALL_WIDTH - 2 * HOLE_MARGIN)
s3d.hole(panel, HOLE_DIAMETER, depth=PANEL_THICKNESS + RIB_HEIGHT + 2 * WALL_THICKNESS, on=hole_frames)