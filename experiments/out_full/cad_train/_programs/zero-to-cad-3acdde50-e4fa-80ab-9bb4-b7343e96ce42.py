import sand3d as s3d

LENGTH = 80.0
BEAM_HEIGHT = 60.0
BEAM_WIDTH = 100.0
FLANGE_THK = 10.0
WEB_THK = 8.0
POCKET_W = 30.0
POCKET_D = 5.0
HOLE_D = 5.0
CHAMFER = 1.0

web_x0 = (BEAM_WIDTH - WEB_THK) / 2
web_x1 = web_x0 + WEB_THK
cut_y = BEAM_HEIGHT / 2
profile = s3d.poly([(0, 0), (BEAM_WIDTH, 0), (BEAM_WIDTH, FLANGE_THK), (web_x1, FLANGE_THK), (web_x1, BEAM_HEIGHT-FLANGE_THK), (BEAM_WIDTH, BEAM_HEIGHT-FLANGE_THK), (BEAM_WIDTH, BEAM_HEIGHT), (0, BEAM_HEIGHT), (0, BEAM_HEIGHT-FLANGE_THK), (web_x0, BEAM_HEIGHT-FLANGE_THK), (web_x0, FLANGE_THK), (0, FLANGE_THK)])
beam = s3d.extrude("Beam", profile, LENGTH)
s3d.split(beam, s3d.Frame((0, cut_y, 0), normal=(0, 1, 0)), keep="below")
s3d.pocket(beam, s3d.rect(POCKET_W, POCKET_D), depth=LENGTH, on=s3d.Frame((BEAM_WIDTH-POCKET_W/2-5, FLANGE_THK/2, 0), normal=(0, 0, -1)))
s3d.hole(beam, HOLE_D, on=(BEAM_WIDTH/2, FLANGE_THK+(BEAM_HEIGHT-2*FLANGE_THK)/2))
s3d.chamfer(beam, CHAMFER, edges="side")