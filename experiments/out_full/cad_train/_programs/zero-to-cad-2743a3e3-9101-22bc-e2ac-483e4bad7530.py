import sand3d as s3d

STUB_WIDTH = 15
STUB_HEIGHT = 30
CUT_WIDTH = 6
CUT_DEPTH = 10

stub = s3d.box("stub", STUB_WIDTH, STUB_WIDTH, STUB_HEIGHT)
s3d.pocket(stub, s3d.rect(CUT_WIDTH, CUT_WIDTH), depth=CUT_DEPTH, on=stub.face("top"))