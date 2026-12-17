# Depth pass 1, part 4 (Dec 17, 2026): closing sections so the top guides pass ~1,800 words.
import importlib.util, os
_s = importlib.util.spec_from_file_location('zh', os.path.join(os.path.dirname(__file__), 'zdeep_helpers.py'))
Z = importlib.util.module_from_spec(_s); _s.loader.exec_module(Z)
H, P, UL, Q = Z.H, Z.P, Z.UL, Z.Q

MORE = {
 'brand-culligan.dc.html': dict(faq_add=[
   Q('What should a Culligan quote include?', 'The exact model numbers, capacity at each salt setting, certification listings, installation items (bypass, drain, permits), the price or monthly fee, service terms and warranty — all in writing.')]),
 'home-sewer-line-cost.dc.html': dict(blocks=[
   H('Questions to ask every sewer contractor'),
   UL('Can I have the camera video and a marked-up sketch of the line?', 'Which method do you recommend, and why not the others?', 'What is included: permits, cleanouts, restoration, disposal?',
      'How long is the warranty, and does it cover the liner or new pipe and the workmanship?', 'Who handles the inspection, and what happens if it fails?'),
   P('Good contractors answer these clearly and in writing. Vague answers, a refusal to share the video, or pressure to sign the same day are reasons to get another quote.'),
 ], faq_add=[Q('Should I replace the whole line or repair one spot?', 'If the camera shows one defect in otherwise sound pipe, a spot repair is often enough. Many defects, old clay or Orangeburg pipe, or a sag usually justify lining or replacement.')]),
 'tr-reverse-osmosis.dc.html': dict(blocks=[
   H('Keeping an RO system clean and safe'),
   P('RO systems remove chlorine, so the storage tank, tubing and faucet can grow bacteria if neglected. Most makers recommend sanitizing the system whenever filters are changed, using a sanitizer they approve. Replace pre-filters on time so chlorine and sediment do not reach the membrane, and replace the post-filter so stored water tastes fresh. If the system sits unused for weeks, drain the tank and refill before drinking.'),
 ], faq_add=[Q('How long does an RO membrane last?', 'Often a few years with good pre-filtration; watch TDS rejection and the maker’s schedule rather than a fixed date.')]),
 'sep-pumping.dc.html': dict(blocks=[
   H('What to do right after pumping'),
   UL('Put lids back securely; replace any cracked lid or riser.', 'Use water normally — the tank refills over the next days and weeks.',
      'Do not add yeast, enzymes or other additives; EPA does not recommend relying on them.', 'File the service report with your house records and note the next due date.'),
 ], faq_add=[Q('How long does septic pumping take?', 'For a typical residential tank, often an hour or so on site once the lids are open; digging to find buried lids adds time.')]),
 'filt-salt-free-vs-softener.dc.html': dict(blocks=[
   H('A quick checklist before you buy either'),
   UL('A recent hardness, iron, manganese and pH test.', 'Your peak flow rate in gallons per minute.', 'Local rules on softener discharge.',
      'Space, drain and power available at the install point.', 'Five-year cost estimate for salt, water, media and service.', 'Independent test data or certification for the exact model.'),
 ], faq_add=[Q('Will a salt-free conditioner make my water feel soft?', 'No. Hardness minerals stay in the water, so lather and feel change little; the goal is less scale buildup.')]),
 'filt-whole-house-ro.dc.html': dict(blocks=[
   H('Whole-house RO on a private well'),
   P('Private wells can change with seasons and drought, so test more than once before sizing. Iron, manganese, hydrogen sulfide and bacteria must be handled before the membranes, and the well must be able to supply the extra water RO sends to drain. Ask a well contractor to confirm the well yield, and plan treatment and storage around the lowest yield you have measured, not the best day.'),
 ], faq_add=[Q('Does whole-house RO need a water softener?', 'Usually some form of scale control is needed ahead of the membranes — a softener or an antiscalant feed — depending on hardness and the designer’s choice.')]),
}
