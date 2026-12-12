# [Currency Distribution](https://www.hackerrank.com/contests/smvec-cse-02-day-02/challenges/currency-distribution/problem?isFullScreen=true)
## Medium
<div class="challenge-body-html"><div class="challenge_problem_statement"><div class="msB challenge_problem_statement_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><p>A bank needs to distribute a specific amount of money to a customer using available currency denominations of ₹2,000, ₹500, ₹200, ₹100, ₹50, and ₹10. The bank wants to use the minimum possible number of notes. Write a program to calculate the number of notes required for each denomination. Always distribute the largest denomination first and use the remaining amount to calculate the next denomination.</p></div></div></div><div class="challenge_input_format"><div class="msB challenge_input_format_title"><p><strong>Input Format</strong></p></div><div class="msB challenge_input_format_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><ul>
<li>A single integer representing the total amount to be distributed.</li>
<li>The amount will be a multiple of ₹10.</li>
</ul></div></div></div><div class="challenge_constraints"><div class="msB challenge_constraints_title"><p><strong>Constraints</strong></p></div><div class="msB challenge_constraints_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><p>No</p></div></div></div><div class="challenge_output_format"><div class="msB challenge_output_format_title"><p><strong>Output Format</strong></p></div><div class="msB challenge_output_format_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><p>Display the number of ₹2,000 notes.
Display the number of ₹500 notes.
Display the number of ₹200 notes.
Display the number of ₹100 notes.
Display the number of ₹50 notes.
Display the number of ₹10 notes.</p></div></div></div><div class="challenge_sample_input"><div class="msB challenge_sample_input_title"><p><strong>Sample Input 0</strong></p></div><div class="msB challenge_sample_input_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><div class="highlight"><pre><span></span><span class="err">187650</span>
</pre></div>
</div></div></div><div class="challenge_sample_output"><div class="msB challenge_sample_output_title"><p><strong>Sample Output 0</strong></p></div><div class="msB challenge_sample_output_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><div class="highlight"><pre><span></span><span class="err">2000 Notes: 93</span>
<span class="err">500 Notes: 3</span>
<span class="err">200 Notes: 0</span>
<span class="err">100 Notes: 1</span>
<span class="err">50 Notes: 1</span>
<span class="err">10 Notes: 0</span>
</pre></div>
</div></div></div><div class="challenge_sample_input"><div class="msB challenge_sample_input_title"><p><strong>Sample Input 1</strong></p></div><div class="msB challenge_sample_input_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><div class="highlight"><pre><span></span><span class="err">12360</span>
</pre></div>
</div></div></div><div class="challenge_sample_output"><div class="msB challenge_sample_output_title"><p><strong>Sample Output 1</strong></p></div><div class="msB challenge_sample_output_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><div class="highlight"><pre><span></span><span class="err">2000 Notes: 6</span>
<span class="err">500 Notes: 0</span>
<span class="err">200 Notes: 1</span>
<span class="err">100 Notes: 1</span>
<span class="err">50 Notes: 1</span>
<span class="err">10 Notes: 1</span>
</pre></div>
</div></div></div></div>