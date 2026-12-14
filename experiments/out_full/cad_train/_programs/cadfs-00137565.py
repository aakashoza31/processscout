import sand3d as s3d
PLATE_WIDTH = 150.0
PLATE_HEIGHT = 98.5
PLATE_THICKNESS = 5.0
INNER_LEFT = -62.5
INNER_LEFT_RIGHT = -17.5
INNER_RIGHT = 1.85
INNER_RIGHT_END = 62.5
INNER_LEFT_HALF_HEIGHT = 38.5
INNER_RIGHT_TOP = 33.5
INNER_RIGHT_BOTTOM = -34.05
RIM_HEIGHT = 1.0
BOSS_HEIGHT = 3.0
BOSS_RADIUS = 4.0
BOSS_HOLE_RADIUS = 2.0
THROUGH_HOLE_RADIUS = 1.5
COUNTERBORE_RADIUS = 2.75
SLOT_DEPTH = 10.0
RAIL_HEIGHT = 5.0
RAIL_WIDTH = 3.0

part = s3d.box('plate', PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
left_panel = s3d.at(s3d.box('left panel', INNER_LEFT_RIGHT-INNER_LEFT, 2*INNER_LEFT_HALF_HEIGHT, RIM_HEIGHT), x=(INNER_LEFT+INNER_LEFT_RIGHT)/2, z=PLATE_THICKNESS)
right_panel = s3d.at(s3d.box('right panel', INNER_RIGHT_END-INNER_RIGHT, INNER_RIGHT_TOP-INNER_RIGHT_BOTTOM, RIM_HEIGHT), x=(INNER_RIGHT+INNER_RIGHT_END)/2, y=(INNER_RIGHT_TOP+INNER_RIGHT_BOTTOM)/2, z=PLATE_THICKNESS)
s3d.join(part, left_panel, right_panel)
boss_frames = s3d.grid(2, 2, 46.5, -50.5).move(x=32.25, y=2.25)
bosses = s3d.at(s3d.cylinder('boss', 2*BOSS_RADIUS, BOSS_HEIGHT), on=boss_frames, z=PLATE_THICKNESS)
s3d.join(part, bosses)
s3d.hole(part, 2*THROUGH_HOLE_RADIUS, on=s3d.grid(2, 2, 36, 67).move(x=-40))
s3d.hole(part, 2*THROUGH_HOLE_RADIUS, on=s3d.grid(2, 2, 120, 88.5))
s3d.hole(part, 2*THROUGH_HOLE_RADIUS, on=boss_frames)
s3d.hole(part, 2*BOSS_HOLE_RADIUS, on=boss_frames, cbore=(2*COUNTERBORE_RADIUS, BOSS_HEIGHT+1))
slots = s3d.at(s3d.box('edge slot', 10.0, SLOT_DEPTH, PLATE_THICKNESS+2.0), on=[s3d.Frame((-72.5,3.5,0)),s3d.Frame((-27.5,3.5,0)),s3d.Frame((27.5,3.5,0)),s3d.Frame((72.5,3.5,0))], z=-1.0)
s3d.cut(part, slots)
recess = s3d.at(s3d.box('rectangular recess', 3.15-(-12.5), 6.0, 2.0), x=(-12.5-3.15)/2, y=(-27.25+21.25)/2, z=PLATE_THICKNESS-2.0)
s3d.cut(part, recess)
rails = s3d.at(s3d.box('lower rail', 10.0, RAIL_WIDTH, RAIL_HEIGHT), on=[s3d.Frame((-60,3.5,0)),s3d.Frame((-27.5,3.5,0)),s3d.Frame((27.5,3.5,0)),s3d.Frame((62.5,3.5,0))], z=PLATE_THICKNESS)
s3d.join(part, rails)
relief = s3d.at(s3d.box('diagonal relief', 3.0, 8.0, 8.0), x=-53.0, y=4.0, z=PLATE_THICKNESS, rz=35.0)
s3d.cut(part, relief)