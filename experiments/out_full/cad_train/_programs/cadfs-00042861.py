import sand3d as s3d

HEIGHT = 195
WALL = 6
OUTER_WIDTH = 150
OUTER_DEPTH = 150
RETURN_LENGTH = 18
PEG_RADIUS = 5.68
PEG_DEPTH = 5
PEG_COUNT = 3
PEG_SPACING = 70
FIRST_PEG_HEIGHT = 30

panel_profile = s3d.poly([(-77.5, 72.5), (-77.5, 54.5), (-71.5, 54.5), (-71.5, 66.5), (66.5, 66.5), (66.5, -71.5), (54.5, -71.5), (54.5, -77.5), (72.5, -77.5), (72.5, 72.5)])
panel = s3d.extrude("Panel", panel_profile, HEIGHT)

def boss_pair(z):
    x_boss = s3d.at(s3d.cylinder("XFaceBoss", PEG_RADIUS * 2, PEG_DEPTH), x=72.5, y=-43.59, z=z, ry=90)
    y_boss = s3d.at(s3d.cylinder("YFaceBoss", PEG_RADIUS * 2, PEG_DEPTH), x=52.41, y=72.5, z=z, rx=-90)
    return [x_boss, y_boss]

s3d.join(panel, [boss_pair(FIRST_PEG_HEIGHT), boss_pair(FIRST_PEG_HEIGHT + PEG_SPACING), boss_pair(FIRST_PEG_HEIGHT + 2 * PEG_SPACING)])