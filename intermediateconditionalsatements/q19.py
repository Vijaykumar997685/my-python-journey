# 19. Take speed and classify:
#     - Slow (< 30)
#     - Normal (30–70)
#     - Fast (> 70)

speed = int(input("enter the speed : "))
if speed <30:
    print("slow")
elif speed>=30 and speed<=70:
    print("normal")
else:
    print("fast")
    