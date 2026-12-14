import sand3d as s3d
LEG_LENGTH = 80.0
LEG_WIDTH = 40.0
THICKNESS = 10.0
WALL_THICKNESS = 4.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 60.0
HOLE_DIA = 4.0
HOLE_CENTER_OFFSET = 20.0
HOLE_SPACING = 30.0
CHAMFER_SIZE = 0.5
RIB_HEIGHT = 5.0
RIB_WIDTH = 6.0
RIB_THICKNESS = 2.0
COUNTERBORE_DIA = 7.0
COUNTERBORE_DEPTH = 2.0
half_length = LEG_LENGTH / 2
half_width = LEG_WIDTH / 2
shift_y = LEG_WIDTH/2-WALL_THICKNESS
outer = s3d.poly([(-half_length, -half_width+shift_y), (half_length, -half_width+shift_y), (half_length, half_length-half_width+shift_y), (half_length-LEG_WIDTH, half_length-half_width+shift_y), (half_length-LEG_WIDTH, half_width+shift_y), (-half_length, half_width+shift_y)])
result = s3d.extrude("L_Body", outer, THICKNESS)
inner = s3d.poly([(-half_length+WALL_THICKNESS, -half_width+WALL_THICKNESS+shift_y), (half_length-WALL_THICKNESS, -half_width+WALL_THICKNESS+shift_y), (half_length-WALL_THICKNESS, half_length-half_width-WALL_THICKNESS+shift_y), (half_length-LEG_WIDTH+WALL_THICKNESS, half_length-half_width-WALL_THICKNESS+shift_y), (half_length-LEG_WIDTH+WALL_THICKNESS, half_width-WALL_THICKNESS+shift_y), (-half_length+WALL_THICKNESS, half_width-WALL_THICKNESS+shift_y)])
cavity = s3d.at(s3d.extrude("Internal_Cavity", inner, THICKNESS-2*WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(result, cavity)
slot = s3d.at(s3d.box("Slot", SLOT_LENGTH, SLOT_WIDTH, THICKNESS+2*WALL_THICKNESS), x=(LEG_LENGTH-SLOT_LENGTH)/2, y=LEG_WIDTH/2-WALL_THICKNESS-SLOT_WIDTH/2+shift_y, z=-WALL_THICKNESS)
s3d.cut(result, slot)
hole_y = LEG_WIDTH/2-WALL_THICKNESS-SLOT_WIDTH-5.0+shift_y
hole_frames = s3d.grid(2, 1, HOLE_SPACING).move(x=LEG_LENGTH/2-WALL_THICKNESS-HOLE_CENTER_OFFSET-HOLE_SPACING/2, y=hole_y)
s3d.hole(result, HOLE_DIA, on=hole_frames)
s3d.hole(result, HOLE_DIA, cbore=(COUNTERBORE_DIA, COUNTERBORE_DEPTH), on=hole_frames)
rib_x = s3d.at(s3d.box("Rib_X", RIB_HEIGHT, RIB_WIDTH, RIB_THICKNESS), x=-(LEG_LENGTH/2-WALL_THICKNESS-RIB_WIDTH/2)+RIB_HEIGHT/2, y=shift_y, z=(THICKNESS-RIB_THICKNESS)/2)
rib_y = s3d.at(s3d.box("Rib_Y", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), x=0, y=-(LEG_LENGTH/2-WALL_THICKNESS-RIB_WIDTH/2)-RIB_HEIGHT/2+shift_y, z=(THICKNESS-RIB_THICKNESS)/2)
s3d.join(result, rib_x, rib_y)
s3d.chamfer(result, CHAMFER_SIZE, angle=20)