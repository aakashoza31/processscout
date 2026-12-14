import sand3d as s3d

WIDTH = 70.0
HEIGHT = 30.0
THICKNESS = 5.0
TAB_WIDTH = 15.0
TAB_HEIGHT = 12.0
HINGE_SLOT_WIDTH = 6.0
HINGE_SLOT_HEIGHT = 20.0
HOLE_DIAMETER = 4.0
HOLE_CLEARANCE_FACTOR = 1.5
HOLE_OFFSET = 12.0
HOLE_SPACING = 10.0
CHAMFER = 0.5
POCKET_DEPTH = 2.0
CBORE_DEPTH = 2.5
CBORE_DIAMETER = 6.0

plate = s3d.extrude("Plate", s3d.poly([(-WIDTH/2, -HEIGHT/2-6), (WIDTH/2, -HEIGHT/2-6), (WIDTH/2, HEIGHT/2-6), (WIDTH/2-TAB_WIDTH, HEIGHT/2-6), (WIDTH/2-TAB_WIDTH, HEIGHT/2+TAB_HEIGHT-6), (-WIDTH/2, HEIGHT/2+TAB_HEIGHT-6)]), THICKNESS)
slot = s3d.box("Hinge slot cutter", THICKNESS, HINGE_SLOT_WIDTH, HINGE_SLOT_HEIGHT)
slot = s3d.at(slot, x=-WIDTH/2+THICKNESS/2, y=-6, z=THICKNESS/2)
s3d.cut(plate, slot)
hole_frames = [(-WIDTH/2+HOLE_OFFSET, -HOLE_SPACING-6), (-WIDTH/2+HOLE_OFFSET, -6), (-WIDTH/2+HOLE_OFFSET, HOLE_SPACING-6)]
s3d.hole(plate, HOLE_DIAMETER, on=hole_frames, cbore=(CBORE_DIAMETER, CBORE_DEPTH))
pocket_tool = s3d.box("Underside pocket", WIDTH-10, HEIGHT-10, POCKET_DEPTH)
pocket_tool = s3d.at(pocket_tool, y=-6, z=0)
s3d.cut(plate, pocket_tool)
s3d.chamfer(plate, CHAMFER, edges="all")