import sand3d as s3d
HUB_RADIUS = 15.0
RIM_OUTER_RADIUS = 45.0
WALL_THICKNESS = 5.0
RIM_WIDTH = 20.0
SECTION_COUNT = 7
VENT_HOLE_DIAMETER = 8.0
VENT_HOLE_OFFSET = 30.0
SPOKE_COUNT = 5
SPOKE_WIDTH = 4.0
SPOKE_DEPTH = 3.0
CHAMFER_SIZE = 0.5

levels = [0.0, RIM_WIDTH / 6, RIM_WIDTH / 2, RIM_WIDTH, RIM_WIDTH * 5 / 3, RIM_WIDTH * 5 / 2, RIM_WIDTH * 7 / 2]
radii = [HUB_RADIUS + (RIM_OUTER_RADIUS - HUB_RADIUS) * (i / 6) for i in range(SECTION_COUNT)]
rim = s3d.revolve("rim", [(0, levels[0]), (radii[0], levels[0]), (radii[1], levels[1]), (radii[2], levels[2]), (radii[3], levels[3]), (radii[4], levels[4]), (radii[5], levels[5]), (radii[6], levels[6]), (0, levels[6])])
inner = s3d.revolve("inner", [(0, levels[0]), (radii[0]-WALL_THICKNESS, levels[0]), (radii[1]-WALL_THICKNESS, levels[1]), (radii[2]-WALL_THICKNESS, levels[2]), (radii[3]-WALL_THICKNESS, levels[3]), (radii[4]-WALL_THICKNESS, levels[4]), (radii[5]-WALL_THICKNESS, levels[5]), (radii[6]-WALL_THICKNESS, levels[6]), (0, levels[6])])
s3d.cut(rim, inner)
s3d.hole(rim, VENT_HOLE_DIAMETER, on=rim.face("bottom").move(x=VENT_HOLE_OFFSET), depth=RIM_WIDTH + 2)
s3d.chamfer(rim, CHAMFER_SIZE, angle=30)
spoke_tool = s3d.box("spoke_tool", SPOKE_WIDTH, SPOKE_DEPTH, RIM_WIDTH)
spoke_frames = s3d.ring(SPOKE_COUNT, 0).move(x=HUB_RADIUS)
spokes = s3d.at(spoke_tool, on=spoke_frames)
s3d.cut(rim, spokes)