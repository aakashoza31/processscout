import sand3d as s3d

LEFT_X = -203.42
RIGHT_X = 202.98
BOTTOM_Y = -148.14
TOP_Y = 410.66
PLATE_THICKNESS = 18.542
EDGE_EXTENSION = 25.4
Z_OFFSET = 25.4

# Source tab x limits, rounded to 0.01 mm; each pair is the ends of one tab.
TOP_TAB_LIMITS = [(-127.22, -38.32), (37.88, 126.78)]
BOTTOM_TAB_LIMITS = [(-126.78, -37.88), (38.32, 127.22)]

def edge_tab(name, limits, y):
    width = limits[1] - limits[0]
    return s3d.at(s3d.box(name, width, EDGE_EXTENSION, PLATE_THICKNESS), x=(limits[0] + limits[1]) / 2 - (LEFT_X + RIGHT_X) / 2, y=y)

width = RIGHT_X - LEFT_X
depth = TOP_Y - BOTTOM_Y
center_y = (BOTTOM_Y + TOP_Y) / 2
plate = s3d.at(s3d.box("Plate", width, depth, PLATE_THICKNESS), y=0)
top_left = edge_tab("TopLeftTab", TOP_TAB_LIMITS[0], TOP_Y + EDGE_EXTENSION / 2 - center_y)
top_right = edge_tab("TopRightTab", TOP_TAB_LIMITS[1], TOP_Y + EDGE_EXTENSION / 2 - center_y)
bottom_left = edge_tab("BottomLeftTab", BOTTOM_TAB_LIMITS[0], BOTTOM_Y - EDGE_EXTENSION / 2 - center_y)
bottom_right = edge_tab("BottomRightTab", BOTTOM_TAB_LIMITS[1], BOTTOM_Y - EDGE_EXTENSION / 2 - center_y)
s3d.join(plate, top_left, top_right, bottom_left, bottom_right)
s3d.at(plate, z=0)