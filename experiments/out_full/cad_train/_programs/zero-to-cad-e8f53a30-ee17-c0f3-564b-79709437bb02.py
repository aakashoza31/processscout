import sand3d as s3d
import math

BASE_WIDTH = 60.0
BASE_HEIGHT = 30.0
BASE_THICKNESS = 8.0
BASE_CHAMFER = 0.8
TAB_WIDTH = 10.0
TAB_HEIGHT = 5.0
TAB_DEPTH = 3.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_SPACING = 40.0
HEX_FLAT_TO_FLAT = 12.0
HEX_HEIGHT = 5.0
BOLT_SHANK_DIA = 4.0
SHANK_LENGTH = 30.0

base = s3d.extrude("AnchorBoltPart", s3d.poly([(-BASE_WIDTH / 2, -BASE_HEIGHT / 2), (BASE_WIDTH / 2, -BASE_HEIGHT / 2), (BASE_WIDTH / 2, -BASE_HEIGHT / 2 + TAB_HEIGHT), (BASE_WIDTH / 2 + TAB_WIDTH, -BASE_HEIGHT / 2 + TAB_HEIGHT), (BASE_WIDTH / 2 + TAB_WIDTH, -BASE_HEIGHT / 2 + TAB_HEIGHT + TAB_DEPTH), (BASE_WIDTH / 2, -BASE_HEIGHT / 2 + TAB_HEIGHT + TAB_DEPTH), (BASE_WIDTH / 2, BASE_HEIGHT / 2), (-BASE_WIDTH / 2, BASE_HEIGHT / 2)]), BASE_THICKNESS)
s3d.chamfer(base, BASE_CHAMFER)
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING))
hex_head = s3d.extrude("HexHead", s3d.polygon(6, 2 * HEX_FLAT_TO_FLAT / math.sqrt(3)), HEX_HEIGHT)
hex_head = s3d.at(hex_head, z=BASE_THICKNESS)
s3d.join(base, hex_head)
shank = s3d.cylinder("Shank", BOLT_SHANK_DIA, SHANK_LENGTH)
shank = s3d.at(shank, z=BASE_THICKNESS + HEX_HEIGHT)
s3d.join(base, shank)