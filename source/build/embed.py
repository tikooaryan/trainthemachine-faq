p="/home/claude/faqpage/index.html"; s=open(p).read()
js=open("/home/claude/scenes/allscenes.js").read(); css=open("/home/claude/scenes/scene.css").read()
a=s.index("/* Clay: a tiny"); b=s.index("\n</script>",a)
s=s[:a]+js+s[b:]
a=s.index("/* 3D clay scenes */\n")+len("/* 3D clay scenes */\n"); b=s.index(".model .hero3d{",a)
s=s[:a]+css+s[b:]
open(p,"w").write(s); print("embedded")
