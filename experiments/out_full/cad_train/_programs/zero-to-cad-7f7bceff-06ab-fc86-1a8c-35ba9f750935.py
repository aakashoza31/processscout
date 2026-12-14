import sand3d as s3d
import math
SHEET_THICKNESS = 5.0
ARM_LENGTH = 80.0
TOTAL_HEIGHT = 60.0
TOTAL_WIDTH = 40.0
LEG_WIDTH = 8.0
HOLE_DIA = 4.0
HOLE_SPACING_Y = 20.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 20.0
CHAMFER_DIST = 1.0
DIAG_DX = TOTAL_WIDTH - LEG_WIDTH
DIAG_DY = TOTAL_HEIGHT
DIAG_LEN = math.hypot(DIAG_DX, DIAG_DY)
DIAG_ANGLE = math.degrees(math.atan2(DIAG_DY, DIAG_DX))
DIAG_X_EXTENT = DIAG_LEN / 2 * math.sin(math.radians(DIAG_ANGLE)) + LEG_WIDTH / 2 * math.cos(math.radians(DIAG_ANGLE))
X_SHIFT = (LEG_WIDTH + DIAG_X_EXTENT + TOTAL_WIDTH) / 2
left = s3d.box("left_leg", LEG_WIDTH, TOTAL_HEIGHT, ARM_LENGTH)
left = s3d.at(left, x=-X_SHIFT)
diagonal = s3d.box("diagonal", LEG_WIDTH, DIAG_LEN, ARM_LENGTH)
diagonal = s3d.at(diagonal, x=LEG_WIDTH-X_SHIFT, rz=-DIAG_ANGLE)
right = s3d.box("right_leg", LEG_WIDTH, TOTAL_HEIGHT, ARM_LENGTH)
right = s3d.at(right, x=TOTAL_WIDTH-LEG_WIDTH-X_SHIFT)
s3d.join(left, diagonal, right)
s3d.hole(left, HOLE_DIA, on=s3d.grid(2, 2, TOTAL_WIDTH-2*LEG_WIDTH, HOLE_SPACING_Y).move(x=TOTAL_WIDTH/2-X_SHIFT))
slot = s3d.box("slot", SLOT_WIDTH, SLOT_LENGTH, ARM_LENGTH)
slot = s3d.at(slot, x=LEG_WIDTH+DIAG_DX/2-X_SHIFT, y=TOTAL_HEIGHT/2, rz=-DIAG_ANGLE)
s3d.cut(left, slot)
s3d.chamfer(left, CHAMFER_DIST)