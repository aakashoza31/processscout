import math

import sand3d as s3d


def trigger_alone():
    b0 = trigger_body()
    return s3d.assembly("trigger_alone", b0)


def trigger_body():
    return s3d.group(
        "trigger_body",
        s3d.transform(trigger("trigger"), x=0, y=0, z=13.55, rx=0, ry=0, rz=0),
    )


def trigger(
    name,
    width=8.5,
    length=47.2,
    height=27.11,
    beam_bottom=5.1,
    beam_top=10.28,
    step_y=9.88,
    nose_y=20.95,
    nose_z=7.69,
    nose_d=5.33,
    hole_d=2.67,
    stem_y=-15.66,
    foot_y=-20.66,
    foot_z=-8.19,
    foot_d=10,
    relief_y=-25.95,
    relief_z=-7.75,
    detent_y=-6.38,
    detent_z=5.07,
    detent_d=3.25,
):
    r = foot_d / 2
    # Side silhouette: raised rail, round nose, detent and hooked lower end.
    profile = s3d.poly(
        [
            (-length / 2, beam_top),
            (-nose_d * 2, beam_top),
            (step_y, height / 2),
            (step_y, beam_top),
            (nose_y, nose_z + nose_d / 2),
            s3d.arc(center=(nose_y, nose_z), r=nose_d / 2, start=90, end=-90),
            (detent_y + detent_d / 2, beam_bottom),
            (detent_y + detent_d / 2, detent_z),
            s3d.arc(center=(detent_y, detent_z), r=detent_d / 2, start=0, end=-180),
            (detent_y - detent_d / 2, beam_bottom),
            (stem_y, beam_bottom),
            (stem_y, foot_z),
            s3d.arc(center=(foot_y, foot_z), r=r, start=0, end=-80),
            (-nose_y, -height / 2),
            (relief_y + r * math.cos(math.radians(40)), relief_z - r * math.sin(math.radians(40))),
            s3d.arc(center=(relief_y, relief_z), r=r, start=-40, end=0),
            (-nose_y, beam_bottom),
            (-length / 2, beam_bottom),
        ]
    )
    part = s3d.extrude(name, profile, width, both=True)
    part = s3d.transform(part, rx=90, rz=90)
    return pivot_bore(part, hole_d, width, nose_y, nose_z)


def pivot_bore(part, diameter, width, y, z):
    return s3d.hole(part, diameter, on=s3d.Frame((width / 2, y, z), normal=(1, 0, 0)))
