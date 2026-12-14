import sand3d as s3d

BASE_LENGTH = 40.0
BASE_WIDTH = 20.0
BASE_THICKNESS = 2.0
RAIL_HEIGHT = 5.0
RAIL_THICKNESS = 2.0
END_WALL_LENGTH = 1.7
END_WALL_WIDTH = 16.5
END_WALL_HEIGHT = 3.0
POST_DEPTH = 5.0

solid = s3d.box("solid", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
rail_y = BASE_WIDTH / 2 - RAIL_THICKNESS / 2
rails = s3d.at(s3d.box("rail", BASE_LENGTH, RAIL_THICKNESS, RAIL_HEIGHT), on=[s3d.Frame((0, -rail_y, BASE_THICKNESS)), s3d.Frame((0, rail_y, BASE_THICKNESS))])
end_wall = s3d.at(s3d.box("end_wall", END_WALL_LENGTH, END_WALL_WIDTH, END_WALL_HEIGHT), x=-BASE_LENGTH / 2 + END_WALL_LENGTH / 2, z=BASE_THICKNESS)
s3d.join(solid, rails, end_wall)

def add_post(x, outer_radius, inner_radius):
    boss = s3d.at(s3d.cylinder("boss", 2 * outer_radius, POST_DEPTH), x=x, z=BASE_THICKNESS)
    s3d.join(solid, boss)
    s3d.hole(solid, 2 * inner_radius, depth=POST_DEPTH, on=s3d.Frame((x, 0, BASE_THICKNESS + RAIL_HEIGHT)))

add_post(-12.0, 2.5, 1.0)
add_post(-4.0, 2.5, 1.05)
add_post(4.0, 3.0, 1.15)
add_post(12.0, 3.0, 1.25)
