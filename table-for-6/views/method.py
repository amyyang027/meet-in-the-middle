from pathlib import Path
import streamlit as st
from ui.theme import show, img, hero

ROOT = Path(__file__).resolve().parents[1]

hero(img("pour", 2200), "The method", "The science of<br>a good table.",
     "An integer program, a column generator, and a few honest numbers. No crystal ball.", short=True)

show("""<div class="sec"><div class="reveal center"><div class="eyebrow">The question</div>
<p class="statement">Given <em>N</em> strangers, a city of venues and three evenings, how do you seat everyone
so the whole city has the <em>best possible night?</em></p><hr class="rule"></div></div>""")

show("""<div class="sec tight"><div class="sechead reveal"><div class="eyebrow">I. The score</div>
<h2>What a good evening <em>is worth</em></h2><p>Each guest's value at a table adds up their taste for the venue and hour,
how well they get along with each tablemate, and subtracts travel time and tolls.</p></div></div>""")
st.latex(r"U_{ig} \;=\; p_{i v_g t_g} \;+\; \tfrac{1}{|S_g|-1}\sum_{j\in S_g\setminus\{i\}} q_{ij}\;-\;\lambda_d\, d_{i v_g t_g}\;-\;\lambda_\tau\,\tau_{i v_g}")
show("""<p style="color:var(--mist);text-align:center">Here <i>p</i> is satisfaction (0 to 10), <i>q</i><sub>ij</sub> is the chemistry between guests
<i>i</i> and <i>j</i>, <i>d</i> is minutes of travel and <i>τ</i> is the bridge toll.</p>""")

c1, c2 = st.columns(2, gap="large")
with c1:
    show("""<div class="sec tight"><div class="mcard reveal" style="border-color:#8197BF"><div class="eyebrow">II. Model A</div>
<h4>The compact MILP</h4><p>Seat guests one by one. Binary <i>x</i><sub>ik</sub> puts guest <i>i</i> at table <i>k</i>, <i>z</i><sub>k</sub> opens the table,
and <i>y</i><sub>ijk</sub> records that <i>i</i> and <i>j</i> share it, linearized with <i>y</i><sub>ijk</sub> ≤ <i>x</i><sub>ik</sub> and <i>y</i><sub>ijk</sub> ≤ <i>x</i><sub>jk</sub>.</p>
<p>Exact, but the relaxation is weak: a fractional guest can be "a sixth at every table", so branch and bound has little to prune.
It stalls from about 18 guests on.</p></div></div>""")
    st.latex(r"\max \sum_{i,k} c_{ik}x_{ik} + \sum_k\sum_{i<j} q_{ij}y_{ijk} - M\sum_i u_i")
    st.latex(r"\textstyle\sum_k x_{ik}+u_i=1,\quad L z_k \le \sum_i x_{ik} \le U z_k")
    st.latex(r"\textstyle 3\sum_{i:\,\ell_i=\ell} x_{ik} - 2\sum_i x_{ik} \le 2 + U s_k")
with c2:
    show("""<div class="sec tight"><div class="mcard reveal" style="border-color:#C8A96A"><div class="eyebrow">III. Model B</div>
<h4>Column generation</h4><p>Choose whole tables instead. Each column <i>g</i> is a complete table with value <i>C</i><sub>g</sub>, and the master
problem picks which tables to open. A pricing step uses the duals <i>π</i><sub>i</sub> and <i>μ</i><sub>vt</sub> to discover new tables worth adding.</p>
<p>The relaxation is tight, every table rule becomes a number per column, and weak duality gives a certified upper bound.</p></div></div>""")
    st.latex(r"\max \sum_g C_g\lambda_g - M\sum_i u_i")
    st.latex(r"\textstyle\sum_g A_{ig}\lambda_g+u_i=1,\quad \sum_{g\in\mathcal G_{vt}}\lambda_g\le R_{vt}")
    st.latex(r"\bar C_g = \sum_{i\in S_g}\big[(1+\sigma_i)U_{ig}-\pi_i\big]-\kappa e_g-\mu_{v_g t_g} > 0")

show("""<div class="sec tight"><div class="sechead reveal"><div class="eyebrow">IV. The add-ons</div>
<h2>Fair, close, <em>and actually full</em></h2></div>
<div class="stats reveal">
 <div class="stat"><b>θ</b><span><span style="color:var(--ivory)">Fairness floor.</span> Weight <i>γ</i> = 10 lifts the worst-off guest from 1.9 to 2.8 for 0.6% of total value.</span></div>
 <div class="stat"><b>λ<sub style="font-size:.4em">d</sub></b><span><span style="color:var(--ivory)">Value of time.</span> Pricing a minute at 0.08 points cuts the average trip from 32 to 24 minutes.</span></div>
 <div class="stat"><b>α</b><span><span style="color:var(--ivory)">No-show guarantee.</span> Each table has at least a 90% chance of four guests, checked with a Poisson-binomial DP.</span></div>
 <div class="stat"><b>ℓ<sub style="font-size:.4em">i</sub></b><span><span style="color:var(--ivory)">Gender is a rule.</span> Ask for a same-gender table and you only get one. Every other table is mixed, with at most 4 of 6 guests sharing a gender. Never traded for points.</span></div>
</div></div>""")

show("""<div class="sec tight"><div class="sechead reveal"><div class="eyebrow">V. The evidence</div>
<h2>What the <em>experiments</em> say</h2><p>From the report. Model B matches Model A's proven optimum on 7 of 8 small instances (and is 0.3% short on the eighth),
beats Greedy by about 20% from 60 guests up, and seats 240 guests in under 15 minutes, all under the gender rule.</p></div></div>""")
for f, cap in [("fig_quality_scale_cg.png", "Quality against the certified bound, solve time, and column generation converging."),
               ("fig_tradeoffs.png", "What the add-ons buy: travel against satisfaction, the fairness floor, and no-show protection."),
               ("fig_map.png", "Random seating against Model B on the same 60 guests.")]:
    show(f"""<div class="reveal" style="background:#F4EFE4;padding:1.6rem 1.6rem 1rem;margin:0 0 .6rem">
<img src="app/static/{f}" style="width:100%;display:block"></div><p style="color:var(--mist);font-size:.9rem;margin-bottom:2.4rem">{cap}</p>""")

show("""<div class="fullbleed band" style="height:60vh"><div class="ph" style="background-image:url('""" + img("skyline_dusk", 2200) + """')"></div>
<div class="q reveal"><small>The fine print</small><p>Borrowed guests. Real math. A slightly smaller city.</p></div></div>""")

show("""<div class="sec"><div class="sechead reveal"><div class="eyebrow">Where the numbers come from</div>
<h2>Nothing made up <em>that could be measured</em></h2><p>Until our own survey is in, the other guests are generated,
but every ingredient has a real source.</p></div>
<div class="reveal" style="max-width:780px;line-height:1.7">
<p><b>Who.</b> Age, gender, drinking habits, budget, interests and favorite cuisines are resampled from 59,946 public
OkCupid profiles of people within 25 miles of San Francisco (Kim and Escobedo-Land, J. Statistics Education).</p>
<p><b>Where they live.</b> Neighborhoods are weighted by Census counts of residents aged 21 to 44, and guests drive
in proportion to local car ownership, 58% overall, as in SFMTA's travel survey.</p>
<p><b>Where they eat.</b> 96 real restaurants, cafes and bars from OpenStreetMap, in the real mix: 62% restaurants,
22% cafes, 16% bars.</p>
<p><b>Getting there.</b> TomTom's measured speeds for each hour (18.5 km/h across the city on a Friday at 7pm),
Muni at 8.2 mph, BART at 35 mph, and the $8.50 Bay Bridge toll for 2026.</p>
<p><b>Showing up.</b> At paid events the median no-show rate is 17%, so each guest shows up with probability 0.83 on average.</p>
</div></div>""")

pdf = ROOT / "report" / "main.pdf"
st.markdown("<br><br>", unsafe_allow_html=True)
if pdf.exists():
    _, mid, _ = st.columns([1, 1, 1])
    with mid:
        st.download_button("Download the full report", pdf.read_bytes(), file_name="Table for 6 - report.pdf",
                           mime="application/pdf", width="stretch")
