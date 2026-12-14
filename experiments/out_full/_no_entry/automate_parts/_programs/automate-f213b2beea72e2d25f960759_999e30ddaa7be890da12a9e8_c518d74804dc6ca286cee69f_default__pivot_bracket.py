import math

import sand3d as s3d


def pivot_bracket_alone():
    b0 = pivot_bracket_body()
    return s3d.assembly("pivot_bracket_alone", b0)


def pivot_bracket_body():
    return s3d.group(
        "pivot_bracket_body",
        s3d.transform(pivot_bracket("pivot_bracket"), x=0, y=0, z=6, rx=0, ry=0, rz=0),
    )


def pivot_bracket(
    name,
    w=41.86,
    length=125.31,
    t=12,
    hole_d=3.9,
    neck=12,
    stem=16.22,
    end_w=24.5,
    ear_pitch=27.36,
    ear_y=-55.41,
    ear_d=14.5,
):
    tip = length / 2
    # One half of the tapered arm; the bottom notch leaves the fork web.
    half_outline = s3d.poly(
        [
            (0, tip),
            (4.17, tip),
            s3d.arc(center=(4.17, tip - 2), r=2, start=90, end=45),
            (11.66, 55.98),
            s3d.arc(center=(10.25, 54.57), r=2, start=45, end=0),
            (neck / 2, 0),
            (stem / 2, -28),
            (stem / 2, ear_y - 5),
            (2.5, ear_y),
            (0, ear_y),
        ]
    )
    half = s3d.extrude(name, half_outline, t, both=True)
    arm = s3d.join(half, s3d.transform(s3d.copy(half), mirror="x"))
    arm = add_fork(arm, ear_pitch, ear_y, ear_d, t, hole_d, stem)
    return arm


def add_fork(arm, pitch, y, d, t, hole_d, stem):
    # The two cheeks span the outside quarters of the thickness.
    cheek_profile = s3d.poly(
        [
            (stem / 2, y + 10),
            (pitch / 2 + d / 2 * 0.4, y + d / 2 * 0.92),
            s3d.arc(center=(pitch / 2, y), r=d / 2, start=66.4, end=-130),
            (stem / 2, y - 5),
        ]
    )
    cheek = s3d.at(s3d.extrude("cheek", cheek_profile, t / 4), z=t / 4)
    cheek = s3d.join(cheek, s3d.transform(s3d.copy(cheek), mirror="x"))
    arm = s3d.join(arm, cheek, s3d.transform(s3d.copy(cheek), mirror="z"))
    s3d.hole(arm, hole_d, on=s3d.grid(2, 1, pitch, on=s3d.Frame((0, y, t / 2))), csk=(7.3, 90))
    s3d.hole(
        arm,
        hole_d,
        on=s3d.grid(2, 1, pitch, on=s3d.Frame((0, y, -t / 2), normal=(0, 0, -1))),
        csk=(7.3, 90),
    )
    return arm
