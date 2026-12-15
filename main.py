import os

TEXT = """FACE LOCK Mara,34:long-oval,soft-square jaw;wide-set almond hazel eyes,1 eye-width apart;straight thick brows;narrow straight nose;thin-upper/full-lower lip;warm-olive porous skin,left-cheek mole;centre-part black hair,hairline clean.No rounder/closer/arched/airbrush.
STYLE+LIGHT:matte gouache,paper grain;palette #1E2A32,#C98A2D,#A44A2A,#F2E6D0 only;soft key cam-left 45deg 4300K,cool rim cam-right,deep soft shadow,high contrast.Imposed,not ambient.
USE:FACE+STYLE verbatim+[SCENE=Kyoto rain][POSE=3/4,gaze camera][WARDROBE=ochre trench][CAMERA=waist-up 50mm];slots-only,same seed+face-ref,low denoise.
SCENESx3:1 Kyoto rain/trench/waist-up.2 Lisbon tram/rust scarf/seated/medium.3 Reykjavik port/cream knit/arms folded/close-up.Locks verbatim.
CHECK pass/fail:eyes wide-almond+mole?likeness-drift brow/nose/lip?light key-L/rim-R/4300K?palette-creep>4 colours?texture grain not plastic?hands 5 fingers?Fail:re-seed+ref,boost anchor,locks untouched.Swap FACE=new character.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write(TEXT)
