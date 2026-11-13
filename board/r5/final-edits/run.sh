#!/bin/bash
# 12.11 ночь, ОС Олега к финальному отбору. Правка Codex по подписке, 0 кредитов, без повторов.
# 1) f2-hologram-panel-gpt: голограмма висит в воздухе - убрать; квартира - кандидат в основной реф квартиры.
# 2) f2-hologram-panel-seedream: голограмму подарка убрать, прибор (высокий шкаф доставки) - отличный, оставить.
# 3) вариант: квартира из (1) + шкаф доставки из (2) вместо стенной панели.
cd "$(dirname "$0")"
A=D:/AI_main/Artifacts/mts-rover/site/board/r5/apartment3
END="No text, no letters, no numbers. Landscape 1536x1024. You MUST call the image generation tool and produce a PNG file - a text-only answer is a failure."
KEEP="Keep EXACTLY the same room, furniture, windows, snowy city outside, girl, pose, hands, gift box, winged ball, delivery device, light and camera angle."
cx() { n=$1; out=$2; p=$3; shift 3; w="w-$n"; mkdir -p "$w"; codex exec --skip-git-repo-check --sandbox workspace-write -C "$w" --output-last-message "$w/codex_final.txt" "$@" \
  "$p After generation, MOVE the file to $A/$out and print ONLY the absolute path on the final line." > "$w/log.txt" 2>&1; }
P1="EDIT the attached image. Remove ONLY the floating translucent hologram of the gift box and its light ring that hang in the air above the delivery panel; fill that area with the clean wall and the wreath as they would look without it. $KEEP $END"
P2="EDIT the attached image. Remove ONLY the floating translucent hologram of the gift box and its light ring hanging in the air between the girl and the tall delivery cabinet; fill that area with the room behind as it would look without it. Keep the tall glass-front delivery cabinet with its open drawer exactly as it is. $KEEP $END"
P3="EDIT the FIRST attached image. Keep EXACTLY its room, windows, snowy city, furniture, wreath, coats, boots, girl, pose, hands, gift box, winged ball, light and camera angle. Replace ONLY the small flush wall delivery panel with the tall free-standing delivery cabinet from the SECOND attached image (dark rounded body, glowing glass front panel with thin light lines, pull-out drawer at the bottom) - the girl takes the gift out of its open drawer. No floating hologram anywhere. Match the light and colour of the first image. $END"
cx noholo-gpt f2-hologram-panel-gpt-noholo.png "$P1" --image=$A/f2-hologram-panel-gpt.png &
cx noholo-sd f2-hologram-panel-seedream-noholo.png "$P2" --image=$A/f2-hologram-panel-seedream.png &
cx combo f2-main-apartment-cabinet-gpt.png "$P3" --image=$A/f2-hologram-panel-gpt.png --image=$A/f2-hologram-panel-seedream.png &
wait; ls $A/*noholo* $A/f2-main-apartment-cabinet* 2>&1
