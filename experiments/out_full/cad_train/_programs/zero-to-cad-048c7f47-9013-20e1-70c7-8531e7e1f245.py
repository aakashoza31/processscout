import sand3d as s3d

CHANNEL_LENGTH = 80.0
CHANNEL_WIDTH = 30.0
CHANNEL_HEIGHT = 20.0
WALL_THICKNESS = 1.0
RIB_DEPTH = 2.0
RIB_WIDTH = 2.0
RIB_SPACING = 10.0
HOLE_DIAMETER = 4.0
HOLE_COUNT = 5
CHAMFER_DISTANCE = 0.5
TAB_WIDTH = 6.0
TAB_HEIGHT = 4.0

half_w = CHANNEL_WIDTH / 2
half_h = CHANNEL_HEIGHT / 2
body_profile = s3d.poly([(-half_w,-half_h),(half_w,-half_h),(half_w,half_h-TAB_HEIGHT),(TAB_WIDTH/2,half_h-TAB_HEIGHT),(TAB_WIDTH/2,half_h),(-TAB_WIDTH/2,half_h),(-TAB_WIDTH/2,half_h-TAB_HEIGHT),(-half_w,half_h-TAB_HEIGHT)])
base = s3d.extrude("Channel", body_profile, CHANNEL_LENGTH)
inner_profile = s3d.poly([(-half_w+WALL_THICKNESS,-half_h+WALL_THICKNESS),(half_w-WALL_THICKNESS,-half_h+WALL_THICKNESS),(half_w-WALL_THICKNESS,half_h-TAB_HEIGHT-WALL_THICKNESS),(TAB_WIDTH/2-WALL_THICKNESS,half_h-TAB_HEIGHT-WALL_THICKNESS),(TAB_WIDTH/2-WALL_THICKNESS,half_h-WALL_THICKNESS),(-TAB_WIDTH/2+WALL_THICKNESS,half_h-WALL_THICKNESS),(-TAB_WIDTH/2+WALL_THICKNESS,half_h-TAB_HEIGHT-WALL_THICKNESS),(-half_w+WALL_THICKNESS,half_h-TAB_HEIGHT-WALL_THICKNESS)])
cavity = s3d.extrude("Cavity", inner_profile, CHANNEL_LENGTH-2*WALL_THICKNESS)
cavity = s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(base, cavity)

rib_count = int(CHANNEL_LENGTH / RIB_SPACING) + 1
rib_cross_width = CHANNEL_WIDTH - 2*WALL_THICKNESS - 2.0
groove_length = rib_cross_width + 2*WALL_THICKNESS
groove = s3d.box("Groove", groove_length, WALL_THICKNESS+RIB_DEPTH, RIB_WIDTH)
groove = s3d.at(groove, y=-half_h+WALL_THICKNESS+RIB_DEPTH/2)
s3d.cut(base, s3d.at(groove, on=s3d.grid(1,rib_count,0,RIB_SPACING)))

hole_spacing = (CHANNEL_LENGTH-2*WALL_THICKNESS)/(HOLE_COUNT-1)
hole_frames = s3d.grid(1,HOLE_COUNT,0,hole_spacing).move(y=half_w)
# Side-facing frames place each hole axis across the +Y wall.
hole_frames = [f.turn(rx=90).move(y=half_w, z=WALL_THICKNESS+i*hole_spacing) for i,f in enumerate([])]
s3d.chamfer(base, CHAMFER_DISTANCE, edges="top bottom", angle=30)
