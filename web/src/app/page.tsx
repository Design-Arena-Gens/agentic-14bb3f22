import Image from "next/image";
import { readFileSync } from "node:fs";
import path from "node:path";

type Task = {
  title: string;
  aim: string;
  problem: string;
  constraints: string[];
  procedure: string[];
  code: string;
  outputImage: { src: string; width: number; height: number; alt: string };
  conclusion: string;
};

const assetsDir = path.join(process.cwd(), "public", "assets");

const tasks: Task[] = [
  {
    title: "Task 1 · Largest Number Finder",
    aim: "Determine the largest number among three integers using nested conditional statements in PHP.",
    problem:
      "Given a fixed set of three integers, design a PHP script that relies solely on nested if statements to identify the greatest value and report the result along with the input data.",
    constraints: [
      "Comparisons must be implemented strictly with nested if statements.",
      "All numbers are predefined within the program to guarantee repeatable execution.",
      "The script should output the provided numbers and the detected largest value.",
    ],
    procedure: [
      "Declare three integer variables and preload them with representative values.",
      "Assume the first number is the greatest, then compare it with the second number.",
      "Within each branch, compare the current candidate against the third number to refine the decision.",
      "Print the original list followed by the final largest value.",
    ],
    code: readFileSync(path.join(assetsDir, "task1_largest.php"), "utf8"),
    outputImage: {
      src: "/assets/task1_output.png",
      width: 536,
      height: 194,
      alt: "Terminal output showing the largest number result.",
    },
    conclusion:
      "With the nested comparisons in place, the script reliably highlights the maximum value among the three inputs.",
  },
  {
    title: "Task 2 · String Reversal with strrev()",
    aim: "Reverse a string in PHP using the native strrev() helper.",
    problem:
      "Craft a PHP program that stores a sample phrase, reverses it with strrev(), and prints both the source phrase and the reversed result to verify correctness.",
    constraints: [
      "The built-in strrev() function must be used for reversing the text.",
      "Input text stays inside the script for consistent, repeatable runs.",
      "Console output should clearly label the original and reversed strings.",
    ],
    procedure: [
      "Populate a variable with the source phrase.",
      "Call strrev() and store the reversed string for display.",
      "Echo the original phrase for context.",
      "Echo the reversed string to demonstrate the transformation.",
    ],
    code: readFileSync(path.join(assetsDir, "task2_reverse_string.php"), "utf8"),
    outputImage: {
      src: "/assets/task2_output.png",
      width: 654,
      height: 194,
      alt: "Terminal output showing the reversed string result.",
    },
    conclusion:
      "The program successfully leverages strrev() to reverse the phrase, presenting both the original and reversed forms.",
  },
];

export default function Home() {
  return (
    <div className="min-h-screen bg-slate-50 px-6 py-12 text-slate-900">
      <main className="mx-auto max-w-5xl space-y-12">
        <header className="rounded-3xl bg-gradient-to-r from-slate-900 via-slate-800 to-slate-700 p-10 text-slate-100 shadow-xl">
          <span className="mb-3 inline-flex items-center gap-2 rounded-full bg-white/10 px-4 py-1 text-sm font-medium backdrop-blur">
            PHP Programming Tasks · Automated Report
          </span>
          <h1 className="text-4xl font-semibold leading-snug md:text-5xl">
            Executed PHP Exercises with Verified Outputs &amp; Downloadable Report
          </h1>
          <p className="mt-4 max-w-2xl text-lg text-slate-300">
            Both PHP tasks were executed in the sandbox environment, captured, and compiled into a professionally formatted PDF. Access the supporting assets and review the workflows below.
          </p>
          <div className="mt-6 flex flex-wrap gap-4">
            <a
              href="/assets/php_tasks_report.pdf"
              className="rounded-full bg-white px-6 py-3 text-sm font-semibold uppercase tracking-wide text-slate-900 shadow-lg transition hover:-translate-y-0.5 hover:shadow-xl"
            >
              Download Project PDF
            </a>
            <a
              href="/assets/task1_largest.php"
              className="rounded-full border border-white/40 px-6 py-3 text-sm font-semibold uppercase tracking-wide text-white transition hover:bg-white/10"
            >
              Task 1 Source
            </a>
            <a
              href="/assets/task2_reverse_string.php"
              className="rounded-full border border-white/40 px-6 py-3 text-sm font-semibold uppercase tracking-wide text-white transition hover:bg-white/10"
            >
              Task 2 Source
            </a>
          </div>
        </header>

        <section className="grid gap-10">
          {tasks.map((task) => (
            <article key={task.title} className="rounded-3xl bg-white p-8 shadow-lg ring-1 ring-slate-200">
              <h2 className="text-2xl font-semibold text-slate-900">{task.title}</h2>
              <div className="mt-6 space-y-6 text-base leading-7 text-slate-700">
                <div>
                  <h3 className="text-lg font-semibold text-slate-900">Aim</h3>
                  <p>{task.aim}</p>
                </div>
                <div>
                  <h3 className="text-lg font-semibold text-slate-900">Problem Statement</h3>
                  <p>{task.problem}</p>
                </div>
                <div>
                  <h3 className="text-lg font-semibold text-slate-900">Constraints</h3>
                  <ul className="mt-2 list-disc space-y-1 pl-6">
                    {task.constraints.map((constraint) => (
                      <li key={constraint}>{constraint}</li>
                    ))}
                  </ul>
                </div>
                <div>
                  <h3 className="text-lg font-semibold text-slate-900">Procedure</h3>
                  <ol className="mt-2 list-decimal space-y-1 pl-6">
                    {task.procedure.map((step) => (
                      <li key={step}>{step}</li>
                    ))}
                  </ol>
                </div>
                <div>
                  <h3 className="text-lg font-semibold text-slate-900">Program</h3>
                  <pre className="mt-2 overflow-x-auto rounded-2xl border border-slate-200 bg-slate-900/95 p-5 text-sm leading-6 text-slate-100 shadow-inner">
                    <code>{task.code}</code>
                  </pre>
                </div>
                <div>
                  <h3 className="text-lg font-semibold text-slate-900">Output</h3>
                  <div className="mt-3 overflow-hidden rounded-2xl border border-slate-200 shadow-inner">
                    <Image
                      src={task.outputImage.src}
                      width={task.outputImage.width * 2}
                      height={task.outputImage.height * 2}
                      alt={task.outputImage.alt}
                      className="w-full bg-slate-950/95"
                    />
                  </div>
                </div>
                <div>
                  <h3 className="text-lg font-semibold text-slate-900">Conclusion</h3>
                  <p>{task.conclusion}</p>
                </div>
              </div>
            </article>
          ))}
        </section>
      </main>
    </div>
  );
}
