import sand3d as s3d
OUTER_RADIUS = 50.0
RING_INNER_RADIUS = 45.0
BASE_THICKNESS = 4.0
BASE_BOTTOM = 25.0
HUB_RADIUS = 25.0
HUB_HEIGHT = 40.0
SPOKE_HALF_WIDTH = 6.0
SPOKE_THICKNESS = 4.0
SPOKE_LENGTH = 46.88
TAB_HALF_WIDTH = 5.0
TAB_HEIGHT = 5.8
TAB_INNER = 44.5
TAB_OUTER = 50.0
spoke_end_x = 46.83
spoke_end_y = 46.57
hub_bottom = BASE_BOTTOM + BASE_THICKNESS
base = s3d.cylinder('rim', 2 * OUTER_RADIUS, BASE_THICKNESS)
s3d.cut(base, s3d.at(s3d.cylinder('inner cut', 2 * RING_INNER_RADIUS, BASE_THICKNESS + 2), z=-1))
hub = s3d.at(s3d.cylinder('hub', 2 * HUB_RADIUS, HUB_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, hub)
north = s3d.at(s3d.box('north spoke', 2 * SPOKE_HALF_WIDTH, spoke_end_x, SPOKE_THICKNESS), y=spoke_end_x / 2, z=BASE_THICKNESS - SPOKE_THICKNESS)
south = s3d.at(s3d.box('south spoke', 2 * SPOKE_HALF_WIDTH, spoke_end_y, SPOKE_THICKNESS), y=-spoke_end_y / 2, z=BASE_THICKNESS - SPOKE_THICKNESS)
east = s3d.at(s3d.box('east spoke', SPOKE_LENGTH, 2 * SPOKE_HALF_WIDTH, SPOKE_THICKNESS), x=SPOKE_LENGTH / 2, z=BASE_THICKNESS - SPOKE_THICKNESS)
west = s3d.at(s3d.box('west spoke', spoke_end_y, 2 * SPOKE_HALF_WIDTH, SPOKE_THICKNESS), x=-spoke_end_y / 2, z=BASE_THICKNESS - SPOKE_THICKNESS)
s3d.join(base, north, south, east, west)
tab_span = TAB_OUTER - TAB_INNER
tab_center = (TAB_OUTER + TAB_INNER) / 2
north_tab = s3d.at(s3d.box('north tab', 2 * TAB_HALF_WIDTH, tab_span, TAB_HEIGHT), y=tab_center, z=BASE_THICKNESS)
south_tab = s3d.at(s3d.box('south tab', 2 * TAB_HALF_WIDTH, tab_span, TAB_HEIGHT), y=-tab_center, z=BASE_THICKNESS)
east_tab = s3d.at(s3d.box('east tab', tab_span, 2 * TAB_HALF_WIDTH, TAB_HEIGHT), x=tab_center, z=BASE_THICKNESS)
west_tab = s3d.at(s3d.box('west tab', tab_span, 2 * TAB_HALF_WIDTH, TAB_HEIGHT), x=-tab_center, z=BASE_THICKNESS)
s3d.join(base, north_tab, south_tab, east_tab, west_tab)