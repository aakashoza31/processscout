import math

import sand3d as s3d


def crank_arm_alone():
    b0 = crank_arm_body()
    return s3d.assembly("crank_arm_alone", b0)


def crank_arm_body():
    return s3d.group(
        "crank_arm_body",
        s3d.transform(crank_arm("crank_arm"), x=0, y=0, z=9.53, rx=0, ry=0, rz=0),
    )


def crank_arm(
    name,
    width=25.4,
    length=63.5,
    thickness=19.05,
    big_bore=19.05,
    small_bore=9.53,
    end_d=15.88,
    big_y=-18.53,
    small_y=24.34,
    wall=3.175,
    crest=-4.89,
    slope_angle=20,
    edge_radius=0.51,
):
    radius = width / 2
    tip = end_d / 2
    bottom = -thickness / 2
    outline = arm_outline(radius, tip, big_y, small_y)
    arm = s3d.at(s3d.extrude(name, outline, thickness), z=bottom)
    arm = s3d.cut(
        arm,
        roof_tool("slope", width * 2, length, thickness / 2, crest, radius, slope_angle, thickness),
    )
    arm = s3d.hole(arm, big_bore, on=(0, big_y))
    arm = s3d.hole(arm, small_bore, on=(0, small_y))
    arm = underside_relief(
        arm,
        outline,
        radius,
        tip,
        big_y,
        small_y,
        wall,
        bottom,
        thickness,
        crest,
        slope_angle,
        length,
    )
    return arm


def arm_outline(radius, tip, big_y, small_y):
    angle = math.degrees(math.asin((radius - tip) / (small_y - big_y)))
    return s3d.poly(
        [
            s3d.arc(center=(0, big_y), r=radius, start=180 - angle, end=360 + angle),
            s3d.arc(center=(0, small_y), r=tip, start=angle, end=180 - angle),
        ]
    )


def side_prism(name, points, width):
    return s3d.at(s3d.extrude(name, s3d.poly(points), width, both=True), rx=90, rz=90)


def roof_tool(name, width, length, height, crest, radius, angle, ceiling):
    radians = math.radians(angle)
    end_y = crest + radius * math.sin(radians)
    end_z = height - radius + radius * math.cos(radians)
    profile = [
        (crest, height),
        s3d.arc(center=(crest, height - radius), r=radius, start=90, end=90 - angle),
        (length, end_z - (length - end_y) * math.tan(radians)),
        (length, ceiling),
        (crest, ceiling),
    ]
    return side_prism(name, profile, width)


def underside_relief(
    arm, outline, radius, tip, big_y, small_y, wall, bottom, thickness, crest, angle, length
):
    tool = s3d.at(s3d.extrude("relief", s3d.offset(outline, -wall), thickness), z=bottom - wall)
    boss = s3d.at(
        s3d.cylinder("boss_clearance", radius * 2, thickness * 2), y=big_y, z=bottom - wall
    )
    end = s3d.at(s3d.cylinder("tip_clearance", tip * 2, thickness * 2), y=small_y, z=bottom - wall)
    tool = s3d.cut(tool, boss, end)
    trim = roof_tool(
        "relief_roof",
        radius * 4,
        length,
        thickness / 2 - wall,
        crest,
        radius - wall,
        angle,
        thickness,
    )
    tool = s3d.cut(tool, trim)
    tool = s3d.fillet(tool, wall / 2)
    return s3d.cut(arm, tool)
