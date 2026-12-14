import sand3d as s3d

HANDLE_LENGTH = 80.0
SHAFT_DIAMETER = 20.0
GRIP_DIAMETER = 40.0
SHAFT_SECTION_LENGTH = 20.0
TRANSITION_LENGTH = 20.0
GRIP_SECTION_LENGTH = 40.0
WALL_THICKNESS = 4.0
CHAMFER_SIZE = 1.5
FILLET_RADIUS = 2.0
SNAP_BOSS_DIAMETER = 10.0
SNAP_BOSS_LENGTH = 12.0
SNAP_CHAMFER = 0.8
THUMB_GROOVE_WIDTH = 15.0
THUMB_GROOVE_DEPTH = 4.0
THUMB_GROOVE_HEIGHT = 30.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 6.0

shaft_radius = SHAFT_DIAMETER / 2
grip_radius = GRIP_DIAMETER / 2
inner_radius = shaft_radius - WALL_THICKNESS
transition_top = SHAFT_SECTION_LENGTH + TRANSITION_LENGTH
grip_top = transition_top + GRIP_SECTION_LENGTH
groove_z = SHAFT_SECTION_LENGTH + TRANSITION_LENGTH + GRIP_SECTION_LENGTH / 2
boss_center_z = SHAFT_SECTION_LENGTH / 2
boss_offset_x = inner_radius - SNAP_BOSS_DIAMETER / 2 + 0.2
cavity_bottom = WALL_THICKNESS
cavity_top = grip_top - WALL_THICKNESS
top_chamfer_start = grip_top - CHAMFER_SIZE
boss_chamfer_start = SNAP_BOSS_LENGTH - SNAP_CHAMFER

handle = s3d.revolve("handle", [(0, 0), (shaft_radius, 0), (shaft_radius, transition_top), (grip_radius, transition_top), (grip_radius, top_chamfer_start), (grip_radius - CHAMFER_SIZE, grip_top), (0, grip_top)])
cavity = s3d.revolve("cavity", [(0, cavity_bottom), (inner_radius, cavity_bottom), (inner_radius, transition_top), (grip_radius - WALL_THICKNESS, transition_top), (grip_radius - WALL_THICKNESS, cavity_top), (0, cavity_top)])
s3d.cut(handle, cavity)
groove = s3d.at(s3d.box("groove_tool", THUMB_GROOVE_WIDTH, THUMB_GROOVE_HEIGHT, THUMB_GROOVE_DEPTH + WALL_THICKNESS), x=shaft_radius + WALL_THICKNESS / 2, z=groove_z - THUMB_GROOVE_DEPTH + (THUMB_GROOVE_DEPTH + WALL_THICKNESS) / 2)
s3d.cut(handle, groove)
boss = s3d.revolve("boss", [(0, 0), (SNAP_BOSS_DIAMETER / 2, 0), (SNAP_BOSS_DIAMETER / 2, boss_chamfer_start), (SNAP_BOSS_DIAMETER / 2 - SNAP_CHAMFER, SNAP_BOSS_LENGTH), (0, SNAP_BOSS_LENGTH)])
boss = s3d.at(boss, x=boss_offset_x, z=boss_center_z)
s3d.join(handle, boss)
rib = s3d.tube("rib", 2 * (inner_radius + RIB_THICKNESS), 2 * inner_radius, RIB_HEIGHT)
rib = s3d.at(rib, z=SHAFT_SECTION_LENGTH / 2)
s3d.join(handle, rib)