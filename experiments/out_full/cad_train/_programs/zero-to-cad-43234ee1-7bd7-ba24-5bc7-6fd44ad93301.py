import sand3d as s3d

BELLOWS_WIDTH = 40.0
BELLOWS_LENGTH = 80.0
BELLOWS_THICKNESS = 6.0
WALL_THICKNESS = 2.0
WAVE_AMPLITUDE = 4.0
WAVE_COUNT = 8
TAB_WIDTH = 20.0
TAB_HEIGHT = 12.0
TAB_DEPTH = 1.0
FILLET_RADIUS = 0.3
CHAMFER_DISTANCE = 0.2

bellows = s3d.box("Bellows", BELLOWS_WIDTH, BELLOWS_LENGTH, BELLOWS_THICKNESS)
s3d.shell(bellows, WALL_THICKNESS)
s3d.chamfer(bellows, CHAMFER_DISTANCE, edges="side", angle=45)
wave_tool = s3d.cylinder("Wave cutter", WAVE_AMPLITUDE * 4, BELLOWS_THICKNESS * 2 + WALL_THICKNESS)
positive_frames = s3d.grid(4, 1, BELLOWS_WIDTH / WAVE_COUNT).move(x=-BELLOWS_WIDTH / WAVE_COUNT / 2, y=WAVE_AMPLITUDE)
negative_frames = s3d.grid(4, 1, BELLOWS_WIDTH / WAVE_COUNT).move(x=BELLOWS_WIDTH / WAVE_COUNT / 2, y=-WAVE_AMPLITUDE)
s3d.cut(bellows, s3d.at(s3d.copy(wave_tool), on=positive_frames), s3d.at(wave_tool, on=negative_frames))