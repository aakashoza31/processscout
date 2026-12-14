import sand3d as s3d

BASE_WIDTH = 80.0
TOP_WIDTH = 40.0
DEPTH = 30.0
HEIGHT = 70.0
CHAMFER_DIST = 1.5

middle_width = (BASE_WIDTH + TOP_WIDTH) / 2
bracket = s3d.loft("Bracket",
    s3d.at(s3d.rect(BASE_WIDTH, DEPTH), z=0),
    s3d.at(s3d.rect(middle_width, DEPTH), z=HEIGHT / 2),
    s3d.at(s3d.rect(TOP_WIDTH, DEPTH), z=HEIGHT),
)
s3d.chamfer(bracket, CHAMFER_DIST, edges="start")