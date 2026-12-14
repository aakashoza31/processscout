import sand3d as s3d

WIDTH = 80
LENGTH = 89.99
THICKNESS = 10
RADIUS = WIDTH / 2
EXTENSION = LENGTH - RADIUS
SLOT_WIDTH = 4
SLOT_LENGTH = 14
SLOT_PITCH = 18

outline = s3d.poly([(-RADIUS, 0), (-RADIUS, EXTENSION), (RADIUS, EXTENSION), (RADIUS, 0), s3d.arc(center=(0, 0), r=RADIUS, start=0, end=-180)])
plate = s3d.extrude("plate", outline, THICKNESS)
slot_tool = s3d.extrude("slot_tool", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), THICKNESS)
slots = s3d.at(slot_tool, on=s3d.grid(1, 3, 0, SLOT_PITCH).move(y=22))
s3d.cut(plate, slots)
