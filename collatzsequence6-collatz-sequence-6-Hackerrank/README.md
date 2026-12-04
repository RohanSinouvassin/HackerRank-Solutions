# [Collatz Sequence 6](https://www.hackerrank.com/contests/smvec-cse-02-day-04-looping/challenges/collatz-sequence-6/problem?isFullScreen=true)
## Medium
<div class="challenge-body-html"><div class="challenge_problem_statement"><div class="msB challenge_problem_statement_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><p>The rules for generating Collatz Sequence are:</p>

<pre><code>If n is even: n = n / 2
If n is odd: n = 3n + 1
</code></pre>

<p>For example, if the starting number is 5 the sequence is:</p>

<pre><code>5 -&gt; 16 -&gt; 8 -&gt; 4 -&gt; 2 -&gt; 1
</code></pre>

<p>It has been proved that for almost all integers, the repeated application of the above rule will result in a sequence that ends at 1.</p>

<p>Given a positive integer, write a program to print this sequence and the number of times this rule needs to be applied in order to reach 1.</p></div></div></div><div class="challenge_input_format"><div class="msB challenge_input_format_title"><p><strong>Input Format</strong></p></div><div class="msB challenge_input_format_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><p>Input consists of a positive integer.</p></div></div></div><div class="challenge_constraints"><div class="msB challenge_constraints_title"><p><strong>Constraints</strong></p></div><div class="msB challenge_constraints_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><p>No Constraints</p></div></div></div><div class="challenge_output_format"><div class="msB challenge_output_format_title"><p><strong>Output Format</strong></p></div><div class="msB challenge_output_format_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><p>Print the numbers in the sequence, one per line and finally print the number of times the rule has to be applied in order to reach 1.</p></div></div></div><div class="challenge_sample_input"><div class="msB challenge_sample_input_title"><p><strong>Sample Input 0</strong></p></div><div class="msB challenge_sample_input_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><div class="highlight"><pre><span class="err">5</span>
</pre></div>
</div></div></div><div class="challenge_sample_output"><div class="msB challenge_sample_output_title"><p><strong>Sample Output 0</strong></p></div><div class="msB challenge_sample_output_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><div class="highlight"><pre><span></span><span class="err">Enter a number</span>
<span class="err">5</span>
<span class="err">16</span>
<span class="err">8</span>
<span class="err">4</span>
<span class="err">2</span>
<span class="err">1</span>
<span class="err">count:5</span>
</pre></div>
</div></div></div><div class="challenge_sample_input"><div class="msB challenge_sample_input_title"><p><strong>Sample Input 1</strong></p></div><div class="msB challenge_sample_input_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><div class="highlight"><pre><span class="err">6</span>
</pre></div>
</div></div></div><div class="challenge_sample_output"><div class="msB challenge_sample_output_title"><p><strong>Sample Output 1</strong></p></div><div class="msB challenge_sample_output_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><div class="highlight"><pre><span></span><span class="err">Enter a number</span>
<span class="err">6</span>
<span class="err">3</span>
<span class="err">10</span>
<span class="err">5</span>
<span class="err">16</span>
<span class="err">8</span>
<span class="err">4</span>
<span class="err">2</span>
<span class="err">1</span>
<span class="err">count:8</span>
</pre></div>
</div></div></div></div>