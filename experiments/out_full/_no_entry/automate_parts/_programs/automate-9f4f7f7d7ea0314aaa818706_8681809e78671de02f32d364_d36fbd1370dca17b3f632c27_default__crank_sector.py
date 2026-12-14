import math

import sand3d as s3d


def crank_sector_alone():
    b0 = crank_sector_body()
    return s3d.assembly("crank_sector_alone", b0)


def crank_sector_body():
    return s3d.group(
        "crank_sector_body",
        s3d.transform(crank_sector("crank_sector"), x=0, y=0, z=30, rx=0, ry=0, rz=0),
    )


def crank_sector(
    name, outer=60, inner=36.83, thickness=25, width=72.68, bore=13, pin=6, arm_height=8.7
):
    radius = outer / 2
    center_x = width / 2 - radius
    left = -width / 2
    end_angle = 180 + math.degrees(math.asin(arm_height / radius))
    arc_end_x = center_x - math.sqrt(radius * radius - arm_height * arm_height)
    outline = s3d.poly(
        [
            (center_x, radius),
            s3d.arc(center=(center_x, 0), r=radius, start=90, end=end_angle - 360),
            (left, -arm_height),
            (left, 0),
            (center_x - inner / 2, 0),
            s3d.arc(center=(center_x, 0), r=inner / 2, start=180, end=90),
            (center_x, radius),
        ]
    )
    sector = s3d.extrude(name, outline, thickness, both=True)
    sector = sector_bores(sector, center_x, left + pin, arm_height, bore, pin)
    return s3d.transform(sector, rx=90)


def sector_bores(ob, center_x, pin_x, arm_height, bore, pin):
    ob = s3d.hole(ob, bore, on=(center_x, 0))
    return s3d.hole(ob, pin, on=(pin_x, -arm_height / 2))
