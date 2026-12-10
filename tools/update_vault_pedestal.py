p = r"C:\Users\Administrator\Desktop\Manthan-Cinematic-Portfolio\src\styles\vault.css"
with open(p, "r", encoding="utf-8") as f:
    c = f.read()

old_pedestal = """  align-items: center;
}
.uni-figure-pedestal {
  position: relative;
  width: 100%;
  border-radius: 12px;
  background: radial-gradient(circle at 50% 30%, rgba(225, 29, 72, 0.12) 0%, rgba(0, 0, 0, 0.4) 75%);
  border: 1px solid rgba(225, 29, 72, 0.25);
  box-shadow: 0 0 35px rgba(225, 29, 72, 0.2), inset 0 0 25px rgba(225, 29, 72, 0.1);
  padding: 24px 16px 0;
  overflow: hidden;
  backdrop-filter: blur(10px);
}
.uni-figure-pedestal::after {
  content: "";
  position: absolute;
  bottom: 0;
  left: 0;
  right: 0;
  height: 60px;
  background: linear-gradient(to top, rgba(10, 10, 12, 1) 0%, transparent 100%);
  pointer-events: none;
}
.uni-figure {
  width: 100%;
  max-width: 260px;
  height: auto;
  display: block;
  margin: 0 auto;
  filter: drop-shadow(0 0 25px rgba(225, 29, 72, 0.4));
  -webkit-mask-image: linear-gradient(to bottom, black 72%, transparent 98%);
  mask-image: linear-gradient(to bottom, black 72%, transparent 98%);
  animation: floatFigure 6s ease-in-out infinite alternate;
}"""

new_pedestal = """  align-items: center;
}
.uni-figure-pedestal {
  position: relative;
  width: 100%;
  border-radius: 12px;
  background: radial-gradient(circle at 50% 25%, rgba(28, 26, 32, 0.9) 0%, rgba(10, 8, 12, 0.98) 80%);
  border: 1px solid rgba(255, 255, 255, 0.14);
  box-shadow: 0 20px 48px rgba(0, 0, 0, 0.9), inset 0 1px 0 rgba(255, 255, 255, 0.12);
  padding: 18px 14px 0;
  overflow: hidden;
  backdrop-filter: blur(14px);
}
.uni-figure-pedestal::after {
  content: "";
  position: absolute;
  bottom: 0;
  left: 0;
  right: 0;
  height: 50px;
  background: linear-gradient(to top, rgba(10, 8, 12, 1) 0%, transparent 100%);
  pointer-events: none;
}
.uni-figure {
  width: 100%;
  max-width: 270px;
  height: auto;
  display: block;
  margin: 0 auto;
  filter: drop-shadow(0 14px 28px rgba(0, 0, 0, 0.85));
  border-radius: 6px;
  animation: floatFigure 6s ease-in-out infinite alternate;
}"""

if old_pedestal in c:
    c = c.replace(old_pedestal, new_pedestal)
    with open(p, "w", encoding="utf-8") as f:
        f.write(c)
    print("Updated pedestal and uni-figure in vault.css")
else:
    print("old_pedestal not found, trying normal replacement")
    # let's do target replace for .uni-figure
    c = c.replace("filter: drop-shadow(0 0 25px rgba(225, 29, 72, 0.4));", "filter: drop-shadow(0 14px 28px rgba(0, 0, 0, 0.85));")
    c = c.replace("rgba(225, 29, 72, 0.12)", "rgba(28, 26, 32, 0.9)")
    c = c.replace("rgba(225, 29, 72, 0.25)", "rgba(255, 255, 255, 0.14)")
    c = c.replace("rgba(225, 29, 72, 0.2)", "rgba(0, 0, 0, 0.9)")
    c = c.replace("rgba(225, 29, 72, 0.1)", "rgba(255, 255, 255, 0.12)")
    with open(p, "w", encoding="utf-8") as f:
        f.write(c)
    print("Fallback replaced colors in vault.css")
