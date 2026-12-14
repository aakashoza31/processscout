import sand3d as s3d

OUTER_DIAMETER = 195.072
INNER_DIAMETER = 152.4
HEIGHT = 152.4
FILLET_RADIUS = 71.12

outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
rim_radius = inner_radius + (outer_radius - inner_radius) * 0.18
body = s3d.revolve("Rounded_annular_body", [(inner_radius, 0), (rim_radius, 0), (82.8, 8.5), (89.9, 20.0), (94.5, 36.0), (97.0, 55.0), (97.536, 76.2), (97.0, 97.4), (94.5, 116.4), (89.9, 132.4), (82.8, 143.9), (rim_radius, HEIGHT), (inner_radius, HEIGHT)])