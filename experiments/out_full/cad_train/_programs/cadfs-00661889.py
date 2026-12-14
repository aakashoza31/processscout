import sand3d as s3d
LOBE_SPACING = 18
LOBE_RADIUS = 9
WEB_HALF_WIDTH = 20
WEB_HALF_THICKNESS = 2.5
EXTRUSION_DEPTH = 68 * 2
EXTRUSION_OFFSET = 25

def lobe(x):
    return s3d.at(s3d.cylinder("lobe", 2 * LOBE_RADIUS, EXTRUSION_DEPTH), x=x)

left = lobe(-LOBE_SPACING)
center = lobe(0)
right = lobe(LOBE_SPACING)
web = s3d.box("web", 2 * WEB_HALF_WIDTH, 2 * WEB_HALF_THICKNESS, EXTRUSION_DEPTH)
s3d.join(left, center, right, web)