import sand3d as s3d

MAIN_DIAMETER = 2.0 * 53.975
TIP_DIAMETER = 2.0 * 38.1
MAIN_DEPTH = 1181.1
SHOULDER_OFFSET = 180.848
TIP_DEPTH = 47.752
UNIFORM_SCALE = 1.6

main_radius = MAIN_DIAMETER / 2 * UNIFORM_SCALE
tip_radius = TIP_DIAMETER / 2 * UNIFORM_SCALE
main_half = MAIN_DEPTH / 2 * UNIFORM_SCALE
shoulder = SHOULDER_OFFSET * UNIFORM_SCALE
tip_depth = TIP_DEPTH * UNIFORM_SCALE
outer = main_half + shoulder + tip_depth
inner = main_half + shoulder
profile = [(0, -outer), (tip_radius, -outer), (tip_radius, -inner), (main_radius, -main_half), (main_radius, main_half), (tip_radius, inner), (tip_radius, outer), (0, outer)]
rod = s3d.revolve("ParametricRod", profile)