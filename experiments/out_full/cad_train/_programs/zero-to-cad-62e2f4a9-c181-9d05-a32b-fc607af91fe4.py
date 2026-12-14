import sand3d as s3d

KNOB_LENGTH = 60
KNOB_WIDTH = 30
KNOB_HEIGHT = 12
WALL_THICKNESS = 2
SLOT_LENGTH = 15
SLOT_WIDTH = 5
HEX_RADIUS = 6
HEX_HEIGHT = 8
CHAMFER_DISTANCE = 0.8
FILLET_RADIUS = 0.5
POCKET_DEPTH = 2

body = s3d.box("Knob", KNOB_LENGTH, KNOB_WIDTH, KNOB_HEIGHT)
boss = s3d.extrude("HexBoss", s3d.polygon(6, 2 * HEX_RADIUS), HEX_HEIGHT, on=body.face("top"))
s3d.join(body, boss)
slot = s3d.box("slot", WALL_THICKNESS + 0.01, SLOT_LENGTH, SLOT_WIDTH)
slot = s3d.at(slot, x=KNOB_LENGTH / 2 - WALL_THICKNESS / 2, z=(KNOB_HEIGHT - SLOT_WIDTH) / 2)
s3d.cut(body, slot)
pocket = s3d.box("pocket", KNOB_LENGTH - 2 * WALL_THICKNESS, KNOB_WIDTH - 2 * WALL_THICKNESS, POCKET_DEPTH + 0.01)
pocket = s3d.at(pocket, z=KNOB_HEIGHT + HEX_HEIGHT - POCKET_DEPTH)
s3d.cut(body, pocket)
s3d.chamfer(body, CHAMFER_DISTANCE, edges="Knob.side")