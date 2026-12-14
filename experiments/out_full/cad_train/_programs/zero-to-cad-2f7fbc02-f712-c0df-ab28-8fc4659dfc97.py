import sand3d as s3d

PLATE_WIDTH = 60.0
PLATE_HEIGHT = 30.0
PLATE_THICKNESS = 0.5
CLIP_SLOT_WIDTH = 12.0
CLIP_SLOT_HEIGHT = 6.0
CLIP_SLOT_OFFSET = 5.0
SPRING_TAB_WIDTH = 4.0
SPRING_TAB_BODY_LEN = 10.0
SPRING_TIP_RADIUS = 2.0
SPRING_TAB_HEIGHT = 5.0
EDGE_FILLET_RADIUS = 0.3

slot_center_y = -PLATE_HEIGHT / 2 + CLIP_SLOT_OFFSET + CLIP_SLOT_HEIGHT / 2
spring_tab_y = -PLATE_HEIGHT / 2 + CLIP_SLOT_OFFSET
plate = s3d.box("Result", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
s3d.fillet(plate, EDGE_FILLET_RADIUS, edges="all")
s3d.hole(plate, 0.01, on=(0, slot_center_y), depth=PLATE_THICKNESS)
slot_tool = s3d.at(s3d.box("ClipSlotCutter", CLIP_SLOT_WIDTH, CLIP_SLOT_HEIGHT, PLATE_THICKNESS), y=slot_center_y)
s3d.cut(plate, slot_tool)
profile = s3d.poly([(0, 0), (0, SPRING_TAB_BODY_LEN - SPRING_TIP_RADIUS), s3d.arc(center=(SPRING_TAB_WIDTH/2, SPRING_TAB_BODY_LEN - SPRING_TIP_RADIUS), r=SPRING_TIP_RADIUS, start=180, end=0), (SPRING_TAB_WIDTH, 0)])
tab = s3d.extrude("SpringTab", profile, SPRING_TAB_HEIGHT)
tab = s3d.at(tab, x=-SPRING_TAB_WIDTH/2, y=spring_tab_y, z=PLATE_THICKNESS)
s3d.fillet(tab, SPRING_TIP_RADIUS * 0.2, edges="top")
s3d.join(plate, tab)