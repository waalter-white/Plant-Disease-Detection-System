
import { createFileRoute, Link } from '@tanstack/react-router';
import {
  ArrowLeft,
  Leaf,
  ShieldCheck,
  Sprout,
  AlertCircle,
} from 'lucide-react';

const plantInformation: Record<
  string,
  {
    name: string;
    description: string;
    symptoms: string[];
    prevention: string[];
  }
> = {
  grape: {
    name: 'Grape',
    description:
      'Powdery mildew is a common fungal disease of grapevines. It can affect leaves, shoots and grape clusters.',
    symptoms: [
      'White or grey powder-like growth on leaves.',
      'Curled or distorted young leaves.',
      'Affected berries may develop damaged surfaces.',
    ],
    prevention: [
      'Maintain good airflow between vines.',
      'Prune dense growth carefully.',
      'Inspect leaves and clusters regularly.',
    ],
  },

  cucumber: {
    name: 'Cucumber',
    description:
      'Powdery mildew can affect cucumber leaves and reduce the plant’s ability to grow healthily.',
    symptoms: [
      'White powdery patches on leaf surfaces.',
      'Yellowing leaves.',
      'Premature drying of affected leaves.',
    ],
    prevention: [
      'Provide sufficient spacing between plants.',
      'Avoid overcrowding.',
      'Inspect older leaves regularly.',
    ],
  },

  squash: {
    name: 'Squash',
    description:
      'Powdery mildew commonly affects squash foliage and can spread across leaves during favourable conditions.',
    symptoms: [
      'White powdery patches on leaves.',
      'Yellowing or browning of foliage.',
      'Premature leaf drying.',
    ],
    prevention: [
      'Allow enough space between plants.',
      'Maintain good air circulation.',
      'Remove heavily affected plant debris appropriately.',
    ],
  },

  rose: {
    name: 'Rose',
    description:
      'Powdery mildew is a familiar fungal disease of roses and can affect young leaves, buds and shoots.',
    symptoms: [
      'White powdery coating on leaves.',
      'Distorted young shoots.',
      'Affected buds may fail to develop normally.',
    ],
    prevention: [
      'Provide good air circulation.',
      'Avoid overcrowding rose bushes.',
      'Inspect new leaves and shoots regularly.',
    ],
  },

  apple: {
    name: 'Apple',
    description:
      'Apple powdery mildew can affect young shoots, leaves and blossoms, especially during susceptible growth stages.',
    symptoms: [
      'White powdery growth on young leaves.',
      'Distorted or curled shoots.',
      'Affected blossoms may develop poorly.',
    ],
    prevention: [
      'Prune affected shoots appropriately.',
      'Maintain an open canopy.',
      'Monitor new growth regularly.',
    ],
  },

  pea: {
    name: 'Pea',
    description:
      'Powdery mildew can affect pea foliage and stems, particularly under favourable environmental conditions.',
    symptoms: [
      'White powdery patches on leaves.',
      'Affected foliage may turn yellow.',
      'Leaves may dry prematurely.',
    ],
    prevention: [
      'Provide suitable spacing.',
      'Maintain airflow around plants.',
      'Inspect foliage throughout the growing season.',
    ],
  },
};

export const Route = createFileRoute('/plants/$plant')({
  component: PlantPage,
});

function PlantPage() {
  const { plant } = Route.useParams();

  const information = plantInformation[plant.toLowerCase()];

  if (!information) {
    return (
      <main className="container page-wrap">
        <h1>Plant not found</h1>

        <Link to="/" className="text-action">
          <ArrowLeft size={16} />
          Back to home
        </Link>
      </main>
    );
  }

  return (
    <main className="container page-wrap">
      <Link to="/" className="text-action">
        <ArrowLeft size={16} />
        Back to home
      </Link>

      <section className="about-hero">
        <div className="container about-hero-inner">
          <div>
            <span className="eyebrow">
              PLANT DISEASE INFORMATION
            </span>

            <h1>
              {information.name}
              <br />
              <em>Powdery mildew</em>
            </h1>

            <p>{information.description}</p>
          </div>

          <div className="scope-number">
            <Leaf size={48} />
            <span>Host plant example</span>
          </div>
        </div>
      </section>

      <section className="section container">
        <h2>Common symptoms</h2>

        <div className="care-grid">
          {information.symptoms.map((symptom) => (
            <article className="care-card" key={symptom}>
              <div className="care-icon">
                <AlertCircle />
              </div>

              <p>{symptom}</p>
            </article>
          ))}
        </div>
      </section>

      <section className="section section-soft">
        <div className="container">
          <h2>Prevention and plant care</h2>

          <div className="care-grid">
            {information.prevention.map((tip) => (
              <article className="care-card" key={tip}>
                <div className="care-icon">
                  <Sprout />
                </div>

                <p>{tip}</p>
              </article>
            ))}
          </div>
        </div>
      </section>

      <section className="section container">
        <div className="scope-card">
          <div>
            <h2>Need a closer look?</h2>

            <p>
              The Plantly image-analysis model is not
              connected yet. These pages provide
              educational information only.
            </p>
          </div>

          <Link to="/upload" className="button button-lime">
            Upload a leaf
          </Link>
        </div>

        <p className="small-note">
          <ShieldCheck size={15} />
          Educational information only. Confirm suspected
          disease with an agricultural expert.
        </p>
      </section>
    </main>
  );
}
