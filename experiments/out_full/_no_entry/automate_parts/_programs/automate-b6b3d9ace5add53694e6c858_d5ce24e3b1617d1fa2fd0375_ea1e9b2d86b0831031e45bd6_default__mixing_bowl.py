import math

import sand3d as s3d


def mixing_bowl_alone():
    b0 = mixing_bowl_body()
    return s3d.assembly("mixing_bowl_alone", b0)


def mixing_bowl_body():
    return s3d.group(
        "mixing_bowl_body",
        s3d.transform(mixing_bowl("mixing_bowl"), x=0, y=0, z=404.4, rx=0, ry=0, rz=0),
    )


def mixing_bowl(
    name,
    diameter=400,
    height=200,
    wall=3,
    boss_d=36,
    boss_h=44.99,
    bore_d=30,
    pitch_radius=150,
    rim_z=3,
    chimney_radius=568.91,
    chimney_ring=1173.83,
):
    r = diameter / 2
    bottom = rim_z - height
    outer = s3d.spline(
        [
            (r, rim_z),
            (r - wall * 2, rim_z - height * 0.25),
            (r * 0.85, rim_z - height * 0.60),
            (r * 0.675, rim_z - height * 0.84),
            (r / 2, bottom),
        ]
    )
    inner = s3d.spline(
        [
            (r / 2, bottom + wall),
            (r * 0.675 - wall, rim_z - height * 0.84 + wall),
            (r * 0.85 - wall, rim_z - height * 0.60 + wall),
            (r - wall * 3, rim_z - height * 0.25),
            (r - wall, rim_z),
        ]
    )
    ring_r = chimney_ring / 2
    top_r = ring_r - chimney_radius
    low_r = ring_r - math.sqrt(chimney_radius**2 - height**2)
    chimney_outer = s3d.arc(
        center=(ring_r, rim_z),
        r=chimney_radius,
        start=180,
        end=180 + math.degrees(math.asin((height - wall) / chimney_radius)),
    )
    chimney_inner = s3d.arc(
        center=(ring_r, rim_z),
        r=chimney_radius + wall,
        start=180 + math.degrees(math.asin(height / (chimney_radius + wall))),
        end=180,
    )
    profile = s3d.poly(
        [
            (r, rim_z),
            outer,
            (low_r, bottom),
            chimney_inner,
            (top_r, rim_z),
            chimney_outer,
            (r / 2, bottom + wall),
            inner,
        ]
    )
    bowl = s3d.revolve(name, profile)
    return add_mounts(bowl, boss_d, boss_h, bore_d, pitch_radius, rim_z - height * 0.61)


def add_mounts(bowl, diameter, height, bore, pitch, top):
    bosses = s3d.at(s3d.cylinder("mount", diameter, height), on=s3d.ring(4, pitch), z=top - height)
    bowl = s3d.join(bowl, bosses)
    return s3d.hole(
        bowl, bore, on=s3d.ring(4, pitch, on=s3d.Frame((0, 0, top))), depth=height + diameter
    )
