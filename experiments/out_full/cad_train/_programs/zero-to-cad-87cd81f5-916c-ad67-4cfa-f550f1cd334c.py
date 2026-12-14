import sand3d as s3d

COVER_LENGTH = 80
COVER_WIDTH = 50
COVER_THICKNESS = 8
WALL_THICKNESS = 2
RIB_HEIGHT = 3
RIB_WIDTH = 6
RIB_SPACING = 10
SNAP_BEAM_LENGTH = 12
SNAP_BEAM_THICKNESS = 2
SNAP_BEAM_HEIGHT = 4
CHAMFER_DIST = 0.5
CABLE_HOLE_DIA = 4

cover = s3d.at(s3d.box("Cover", COVER_LENGTH, COVER_WIDTH, COVER_THICKNESS), x=-SNAP_BEAM_LENGTH / 2, z=SNAP_BEAM_HEIGHT / 2)
cavity = s3d.box("Cavity", COVER_LENGTH - 2 * WALL_THICKNESS, COVER_WIDTH - 2 * WALL_THICKNESS, COVER_THICKNESS - 2 * WALL_THICKNESS + WALL_THICKNESS)
cavity = s3d.at(cavity, x=-SNAP_BEAM_LENGTH / 2, z=-WALL_THICKNESS / 2 + SNAP_BEAM_HEIGHT / 2)
s3d.cut(cover, cavity)
ribs = s3d.at(s3d.box("Ribs", COVER_LENGTH - 2 * WALL_THICKNESS, RIB_WIDTH, RIB_HEIGHT), x=-SNAP_BEAM_LENGTH / 2, z=WALL_THICKNESS + SNAP_BEAM_HEIGHT / 2)
ribs = s3d.at(ribs, on=s3d.grid(1, 5, 0, RIB_SPACING))
s3d.join(cover, ribs)
beam = s3d.at(s3d.box("Snap beam", SNAP_BEAM_LENGTH, SNAP_BEAM_THICKNESS, SNAP_BEAM_HEIGHT), x=COVER_LENGTH / 2, z=0)
s3d.join(cover, beam)
hole_tool = s3d.extrude("Cable hole tool", s3d.circle(CABLE_HOLE_DIA), COVER_WIDTH + 2 * WALL_THICKNESS, both=True)
hole_tool = s3d.at(hole_tool, x=-SNAP_BEAM_LENGTH / 2, z=COVER_THICKNESS / 2 + SNAP_BEAM_HEIGHT / 2, rx=90)
s3d.cut(cover, hole_tool)
s3d.chamfer(cover, CHAMFER_DIST, edges="top")