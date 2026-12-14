import math

import sand3d as s3d


def drive_piston_alone():
    b0 = drive_piston_body()
    return s3d.assembly("drive_piston_alone", b0)


def drive_piston_body():
    return s3d.group(
        "drive_piston_body",
        s3d.transform(drive_piston("drive_piston"), x=0, y=0, z=4.3, rx=0, ry=0, rz=0),
    )


def drive_piston(
    name,
    w=20,
    d=18.5,
    h=8.6,
    flange_t=2.5,
    flange_y=4,
    bore_d=3,
    bore_pitch=12,
    stem_d=4.9,
    stem_l=6,
    pin_d=1.9,
    pin_l=4.5,
    boss_d=4.8,
    boss_l=3,
    nib_d=0.3,
):
    flange = s3d.extrude(name, s3d.circle(w), flange_t, both=True)
    clip = s3d.extrude("flange limits", s3d.rect(w, h), flange_t, both=True)
    flange = s3d.intersect(flange, clip)
    flange = s3d.at(flange, rx=90, y=flange_y)
    flange = flange_bores(flange, bore_d, bore_pitch, flange_y + flange_t / 2)
    shoulder_y = flange_y - flange_t / 2
    stem = s3d.at(s3d.cylinder("stem", stem_d, stem_l), rx=90, y=shoulder_y)
    cone_l = (stem_d - pin_d) / 2
    taper = s3d.at(s3d.cone("taper", stem_d, cone_l, d2=pin_d), rx=90, y=shoulder_y - stem_l)
    pin = s3d.at(s3d.cylinder("pin", pin_d, pin_l), rx=90, y=shoulder_y - stem_l - cone_l)
    boss_end = flange_y + flange_t / 2 + boss_l
    boss = s3d.at(s3d.cylinder("boss", boss_d, boss_l), rx=90, y=boss_end)
    nib = s3d.at(s3d.cylinder("nib", nib_d, d / 2 - boss_end), rx=90, y=d / 2)
    return s3d.join(flange, stem, taper, pin, boss, nib)


def flange_bores(ob, diameter, pitch, face_y):
    frame = s3d.Frame((0, face_y, 0), normal=(0, 1, 0))
    return s3d.hole(ob, diameter, on=s3d.grid(2, 1, pitch, on=frame))
