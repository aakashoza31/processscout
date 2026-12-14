import sand3d as s3d
import math

JAW_LENGTH = 80.0
JAW_WIDTH = 30.0
JAW_THICKNESS = 10.0
POCKET_WIDTH = 15.0
POCKET_DEPTH = 20.0
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 8.0
CLEARANCE_DIA = 5.0
COUNTERSINK_ANGLE = 45.0
CHAMFER_SIZE = 0.5
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_OFFSET = 5.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 30.0
SLOT_OFFSET = 10.0
BOSS_OFFSET_X = 0.0

body = s3d.box("Jaw", JAW_WIDTH, JAW_LENGTH, JAW_THICKNESS)
s3d.pocket(body, s3d.rect(POCKET_WIDTH, POCKET_DEPTH), depth=JAW_THICKNESS / 4, on=body.face("top"))
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), x=BOSS_OFFSET_X, y=0, z=JAW_THICKNESS * 3 / 4)
s3d.join(body, boss)
s3d.hole(body, CLEARANCE_DIA, depth=JAW_THICKNESS + BOSS_HEIGHT, on=body.face("top"), csk=(BOSS_HEIGHT + JAW_THICKNESS, COUNTERSINK_ANGLE))
s3d.chamfer(body, CHAMFER_SIZE, edges="side")
mount_frames = s3d.grid(2, 1, JAW_WIDTH - 2 * MOUNT_HOLE_OFFSET, on=s3d.Frame((0, 0, JAW_THICKNESS / 2), normal=(0, 1, 0), up=(0, 0, 1)))
s3d.hole(body, MOUNT_HOLE_DIA, on=mount_frames)
slot_tool = s3d.extrude("Relief slot", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), JAW_THICKNESS + CHAMFER_SIZE * 4)
slot_tool = s3d.at(slot_tool, on=s3d.Frame((JAW_WIDTH / 2 - JAW_THICKNESS / 2, SLOT_OFFSET, JAW_THICKNESS / 2), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.cut(body, slot_tool)