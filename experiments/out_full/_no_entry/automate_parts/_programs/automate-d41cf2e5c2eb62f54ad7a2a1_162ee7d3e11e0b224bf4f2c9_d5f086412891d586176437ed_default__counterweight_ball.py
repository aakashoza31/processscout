import math

import sand3d as s3d


def counterweight_ball_alone():
    b0 = counterweight_ball_body()
    return s3d.assembly("counterweight_ball_alone", b0)


def counterweight_ball_body():
    return s3d.group(
        "counterweight_ball_body",
        s3d.transform(
            counterweight_ball("counterweight_ball"), x=0, y=0, z=110.64, rx=0, ry=0, rz=0
        ),
    )


def counterweight_ball(
    name,
    width=84.9,
    diameter=221.27,
    bore_d=70.43,
    bore_length=12.41,
    outer_r=84.95,
    inner_r=69.89,
    inner_ring=52.84,
):
    outer_ring_r = diameter / 2 - outer_r
    inner_ring_r = inner_ring / 2
    tip = width / 2
    back = -tip
    outer_c = tip - math.sqrt(outer_r**2 - (bore_d / 2 - outer_ring_r) ** 2)
    inner_c = tip - bore_length - math.sqrt(inner_r**2 - (bore_d / 2 - inner_ring_r) ** 2)
    profile = shell_profile(
        back,
        tip,
        bore_d / 2,
        bore_length,
        outer_ring_r,
        outer_c,
        outer_r,
        inner_ring_r,
        inner_c,
        inner_r,
    )
    return s3d.at(s3d.revolve(name, profile), ry=90)


def shell_profile(
    back, tip, bore_r, bore_length, outer_ring_r, outer_c, outer_r, inner_ring_r, inner_c, inner_r
):
    outer_start = math.degrees(math.asin((back - outer_c) / outer_r))
    outer_end = math.degrees(math.acos((bore_r - outer_ring_r) / outer_r))
    inner_start = math.degrees(math.acos((bore_r - inner_ring_r) / inner_r))
    inner_end = math.degrees(math.asin((back - inner_c) / inner_r))
    return s3d.poly(
        [
            s3d.arc(center=(outer_ring_r, outer_c), r=outer_r, start=outer_start, end=outer_end),
            (bore_r, tip - bore_length),
            s3d.arc(center=(inner_ring_r, inner_c), r=inner_r, start=inner_start, end=inner_end),
        ]
    )
