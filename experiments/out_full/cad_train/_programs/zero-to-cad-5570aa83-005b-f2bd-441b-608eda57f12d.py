import sand3d as s3d

PANEL_WIDTH = 80
PANEL_HEIGHT = 80
PANEL_THICKNESS = 5
MESH_MARGIN = 5
UNDERCUT_DEPTH = 0.6
UNDERCUT_EXPANSION = 0.2
MOUNT_HOLE_DIAMETER = 3
MOUNT_HOLE_OFFSET = 10
CHAMFER_SIZE = 0.5
NUM_COLS = 6
NUM_ROWS = 3
RIB_THICKNESS = 2
RIB_WIDTH = 5

mesh_area_width = PANEL_WIDTH - 2 * MESH_MARGIN
hex_side = mesh_area_width / ((NUM_COLS - 1) * 1.5 + 1)
spacing_x = 1.5 * hex_side
spacing_y = 3 ** 0.5 * hex_side
base = s3d.box('panel', PANEL_WIDTH, PANEL_HEIGHT, PANEL_THICKNESS)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, PANEL_WIDTH - 2 * MOUNT_HOLE_OFFSET, PANEL_HEIGHT - 2 * MOUNT_HOLE_OFFSET))
vent_points = [(-35, -35), (-35 + spacing_x, -35), (-35 + 2 * spacing_x, -35), (-35 + 3 * spacing_x, -35), (-35 + 4 * spacing_x, -35), (-35 + 5 * spacing_x, -35), (-35 + spacing_x / 2, -35 + spacing_y), (-35 + 1.5 * spacing_x, -35 + spacing_y), (-35 + 2.5 * spacing_x, -35 + spacing_y), (-35 + 3.5 * spacing_x, -35 + spacing_y), (-35 + 4.5 * spacing_x, -35 + spacing_y), (-35 + 5.5 * spacing_x, -35 + spacing_y), (-35, -35 + 2 * spacing_y), (-35 + spacing_x, -35 + 2 * spacing_y), (-35 + 2 * spacing_x, -35 + 2 * spacing_y), (-35 + 3 * spacing_x, -35 + 2 * spacing_y), (-35 + 4 * spacing_x, -35 + 2 * spacing_y), (-35 + 5 * spacing_x, -35 + 2 * spacing_y)]
vent_frames = [s3d.Frame((x, y, 0)) for x, y in vent_points]
vent_tool = s3d.extrude('vent cutter', s3d.polygon(6, hex_side), PANEL_THICKNESS + UNDERCUT_DEPTH + RIB_THICKNESS)
s3d.cut(base, s3d.at(vent_tool, on=vent_frames, z=-UNDERCUT_DEPTH))
relief_tool = s3d.extrude('relief cutter', s3d.polygon(6, hex_side + UNDERCUT_EXPANSION), UNDERCUT_DEPTH)
s3d.cut(base, s3d.at(relief_tool, on=vent_frames, z=0))
ribs = [s3d.at(s3d.box('top rib', PANEL_WIDTH, RIB_WIDTH, RIB_THICKNESS), z=PANEL_THICKNESS), s3d.at(s3d.box('bottom rib', PANEL_WIDTH, RIB_WIDTH, RIB_THICKNESS), z=0), s3d.at(s3d.box('left rib', RIB_WIDTH, PANEL_HEIGHT, RIB_THICKNESS), z=PANEL_THICKNESS + RIB_THICKNESS), s3d.at(s3d.box('right rib', RIB_WIDTH, PANEL_HEIGHT, RIB_THICKNESS), z=PANEL_THICKNESS - RIB_THICKNESS)]
s3d.join(base, ribs)
s3d.chamfer(base, CHAMFER_SIZE, angle=10)