import sand3d as s3d
import math

BEAM_LENGTH = 80.0
BEAM_HEIGHT = 60.0
BEAM_WIDTH = 30.0
FLANGE_THICKNESS = 8.0
WEB_THICKNESS = 5.0
PENTAGON_SIDE = 4.0
HOLE_SPACING = 15.0
NUM_HOLES = 3
FILLET_RADIUS = 2.0

beam = s3d.box("Beam", BEAM_WIDTH, FLANGE_THICKNESS, BEAM_LENGTH)
beam = s3d.at(beam, z=0)
web = s3d.box("Web", WEB_THICKNESS, BEAM_HEIGHT - 2 * FLANGE_THICKNESS, BEAM_LENGTH)
web = s3d.at(web, z=0)
flanges = s3d.box("Flanges", BEAM_WIDTH, FLANGE_THICKNESS, BEAM_LENGTH)
flanges = s3d.at(flanges, y=-(BEAM_HEIGHT-FLANGE_THICKNESS)/2)
upper = s3d.at(s3d.copy(flanges), y=(BEAM_HEIGHT-FLANGE_THICKNESS)/2)
s3d.delete(beam)
beam = s3d.join(web, flanges, upper)
profile_radius = PENTAGON_SIDE / (2 * math.sin(math.pi / 5))
tool = s3d.extrude("Pentagon cutter", s3d.polygon(5, 2 * profile_radius), BEAM_WIDTH + 2 * FILLET_RADIUS)
tool = s3d.at(tool, x=0, y=-BEAM_HEIGHT/2 + FLANGE_THICKNESS, z=15, ry=90)
extra = s3d.at(s3d.copy(tool), z=30)
last = s3d.at(s3d.copy(tool), z=45)
s3d.cut(beam, [tool, extra, last])