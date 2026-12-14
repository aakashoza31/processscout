import sand3d as s3d

LEG_LENGTH = 80.0
LEG_WIDTH = 30.0
THICKNESS = 5.0
SLOT_WIDTH = 10.0
SLOT_DEPTH = 20.0
CHAMFER_DISTANCE = 0.5
RIB_THICKNESS = 2.0
RIB_HEIGHT = 25.0
RIB_WIDTH = 5.0

bracket = s3d.extrude("Bracket", s3d.poly([(-40, -40), (-10, -40), (-10, -10), (40, -10), (40, 40), (-40, 40)]), THICKNESS)
slot = s3d.at(s3d.extrude("Slot tool", s3d.rect(SLOT_WIDTH, SLOT_DEPTH), THICKNESS + RIB_THICKNESS + 2 * CHAMFER_DISTANCE), x=-LEG_WIDTH / 2, z=-1)
s3d.cut(bracket, slot)
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), x=-LEG_LENGTH / 2 + LEG_WIDTH / 2, y=-LEG_LENGTH / 2 + LEG_WIDTH / 2, z=THICKNESS)
s3d.join(bracket, rib)
s3d.chamfer(bracket, CHAMFER_DISTANCE, edges="side")