import math

import sand3d as s3d


def toothed_saw_blade_alone():
    b0 = toothed_saw_blade_body()
    return s3d.assembly("toothed_saw_blade_alone", b0)


def toothed_saw_blade_body():
    return s3d.group(
        "toothed_saw_blade_body",
        s3d.transform(toothed_saw_blade("toothed_saw_blade"), x=0, y=0, z=159.31, rx=0, ry=0, rz=0),
    )


def toothed_saw_blade(
    name,
    t=18,
    bore=45.21,
    root_d=277.68,
    tooth_d=127.61,
    gullet_d=76.39,
    tooth_radius=102.82,
    gullet_radius=141.01,
    count=20,
    fixing_d=8,
    inner_pitch=35,
    outer_pitch=100,
):
    blade = s3d.extrude(name, s3d.circle(root_d), t, both=True)
    tooth = tooth_segment(root_d / 2, tooth_d / 2, gullet_d / 2, tooth_radius, gullet_radius, t)
    s3d.join(blade, s3d.at(tooth, on=s3d.ring(count, 0)))
    s3d.hole(blade, bore)
    mounting_holes(blade, fixing_d, inner_pitch, outer_pitch)
    return s3d.at(blade, rx=90)


def tooth_segment(root, convex, concave, convex_center, concave_center, thickness):
    spacing = concave_center - convex_center
    x = (convex * convex - concave * concave + spacing * spacing) / (2 * spacing)
    y = math.sqrt(convex * convex - x * x)
    root_x = (root * root + convex_center * convex_center - convex * convex) / (2 * convex_center)
    root_y = math.sqrt(root * root - root_x * root_x)
    notch_x = (root * root + concave_center * concave_center - concave * concave) / (
        2 * concave_center
    )
    notch_y = math.sqrt(root * root - notch_x * notch_x)
    degrees = 180 / math.pi
    outline = s3d.poly(
        [
            (root_x, root_y),
            s3d.arc(
                center=(convex_center, 0),
                r=convex,
                start=math.atan2(root_y, root_x - convex_center) * degrees,
                end=math.atan2(y, x) * degrees,
            ),
            s3d.arc(
                center=(concave_center, 0),
                r=concave,
                start=math.atan2(y, x - spacing) * degrees,
                end=math.atan2(notch_y, notch_x - concave_center) * degrees,
            ),
        ]
    )
    return s3d.extrude("tooth", outline, thickness, both=True)


def mounting_holes(blade, diameter, inner_pitch, outer_pitch):
    s3d.hole(blade, diameter, on=s3d.ring(3, inner_pitch, start=270))
    s3d.hole(blade, diameter, on=s3d.ring(3, outer_pitch, start=90))
