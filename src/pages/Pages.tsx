
import { useRef, useState } from 'react';
import { Link, useNavigate } from '@tanstack/react-router';
import {
  ArrowRight,
  ArrowUpRight,
  Check,
  ChevronRight,
  CircleHelp,
  CloudUpload,
  Droplets,
  Flower2,
  Image as ImageIcon,
  Leaf,
  LockKeyhole,
  ScanLine,
  ShieldCheck,
  Sprout,
  Sun,
  Upload,
  X,
  Clock3,
  CircleUserRound,
  Search,
  AlertCircle,
  Eye,
  EyeOff,
  BookOpen,
  FlaskConical,
  Shovel,
  Bug,
  Wind,
  FileImage,
  History,
  LayoutDashboard,
  Heart,
} from 'lucide-react';

import { usePlantly } from '../context/PlantlyContext';
import {
  Button,
  Eyebrow,
  Notice,
  SectionTitle,
} from '../components/UI';

const heroPhoto =
  'https://images.unsplash.com/photo-1500382017468-9049fed747ef?auto=format&fit=crop&w=1800&q=85';

const diseasePhoto =
  'https://images.unsplash.com/photo-1599685315640-6ec7c6f8f2b4?auto=format&fit=crop&w=1000&q=85';

const leafPhoto =
  'https://images.unsplash.com/photo-1599685315640-6ec7c6f8f2b4?auto=format&fit=crop&w=900&q=85';

function PageHead({
  eyebrow,
  title,
  body,
}: {
  eyebrow: string;
  title: string;
  body: string;
}) {
  return (
    <div className="page-head">
      <Eyebrow>{eyebrow}</Eyebrow>
      <h1>{title}</h1>
      <p>{body}</p>
    </div>
  );
}

// HOMEPAGE

const plants = [
  'Grape',
  'Cucumber',
  'Squash',
  'Rose',
  'Apple',
  'Pea',
];

export function HomePage() {
  return (
    <>
      <section className="hero container">
        <div className="hero-copy">
          <Eyebrow>PLANT HEALTH, MADE CLEARER</Eyebrow>

          <h1>
            One disease.
            <br />
            Many plants.
            <br />
            <em>Clearer screening.</em>
          </h1>

          <p className="hero-lede">
            A focused plant-health project exploring powdery
            mildew across multiple host plants, with an
            image-first screening workflow and practical
            care education.
          </p>

          <div className="hero-actions">
            <Link
              className="button button-lime"
              to="/upload"
            >
              Detect Plant Disease
              <ArrowUpRight size={17} />
            </Link>

            <Link
              className="text-action"
              to="/about"
            >
              Explore how it works
              <ArrowRight size={16} />
            </Link>
          </div>

          <div className="hero-proof">
            <span>
              <ShieldCheck size={16} />
              Image-first workflow
            </span>

            <span>
              <Leaf size={16} />
              Plant care education
            </span>
          </div>
        </div>

        <div className="hero-visual">
          <img
            src={heroPhoto}
            alt="Sunlit agricultural fields and green growing landscape"
          />

          <div className="hero-caption">
            <span className="caption-icon">
              <Sprout size={17} />
            </span>

            <span>
              <b>Grow with a little more clarity</b>
              <small>
                Thoughtful tools for everyday plant care
              </small>
            </span>
          </div>
        </div>
      </section>

      <section className="section section-soft">
        <div className="container">
          <SectionTitle
            eyebrow="A SIMPLE, THOUGHTFUL FLOW"
            title="A little insight goes a long way."
            body="From a photo to practical next steps, Plantly is designed to make plant health feel less overwhelming."
            center
          />

          <div className="steps-grid">
            {[
              {
                n: '01',
                icon: CloudUpload,
                title: 'Upload a leaf',
                body: 'Take a clear photo of your plant leaf and add it to your workspace.',
              },
              {
                n: '02',
                icon: ScanLine,
                title: 'Explore the image',
                body: 'The planned screening workflow is designed around a focused leaf image.',
              },
              {
                n: '03',
                icon: Sprout,
                title: 'Care with confidence',
                body: 'Explore general plant-care guidance and know when to ask an expert.',
              },
            ].map((step) => (
              <article
                className="step-card"
                key={step.n}
              >
                <div className="step-top">
                  <span>{step.n}</span>
                  <step.icon size={23} />
                </div>

                <h3>{step.title}</h3>
                <p>{step.body}</p>
              </article>
            ))}
          </div>

          
        </div>
      </section>

      <section className="section container feature-split">
        <div className="feature-photo">
          <img
            src={diseasePhoto}
            alt="Illustrative close-up leaf texture"
          />

          <div className="photo-label">
            <Leaf size={16} />
            From your garden to your field
          </div>
        </div>

        <div className="feature-copy">
          <Eyebrow>BUILT FOR CURIOUS GROWERS</Eyebrow>

          <h2>
            Better tools.
            <br />
            <em>Healthier growth.</em>
          </h2>

          <p>
            Plant health starts with noticing the small things.
            Plantly brings image-first workflows and accessible
            care education together in one calm, simple experience.
          </p>

          <div className="feature-list">
            <div>
              <span>
                <ScanLine />
              </span>

              <div>
                <b>AI-powered detection</b>
                <small>
                  A planned screening workflow focused only on
                  powdery mildew. Analysis is not active yet.
                </small>
              </div>
            </div>

            <div>
              <span>
                <BookOpen />
              </span>

              <div>
                <b>Practical plant knowledge</b>
                <small>
                  Understand the everyday habits that support
                  healthier plants.
                </small>
              </div>
            </div>

            <div>
              <span>
                <ShieldCheck />
              </span>

              <div>
                <b>Clear, honest guidance</b>
                <small>
                  Know what the tool can do today and where
                  expert advice matters.
                </small>
              </div>
            </div>
          </div>

          <Link
            to="/about"
            className="text-action"
          >
            Meet the platform
            <ArrowRight size={16} />
          </Link>
        </div>
      </section>

      <section className="section section-soft">
        <div className="container">
          <SectionTitle
            eyebrow="ONE DISEASE · MANY HOST PLANTS"
            title="Powdery mildew across different plants."
            body="Plantly's revised project focus is a single disease: powdery mildew. The planned dataset will include affected examples from multiple plant species."
          />

          <div className="crop-grid">
            {plants.map((plant) => (
              <Link
                key={plant}
                to="/about"
                className="crop-card"
              >
                <span>
                  <Leaf size={24} />
                </span>

                <b>{plant}</b>
                <small>Host plant example</small>
              </Link>
            ))}
          </div>

          <p className="small-note">
            These are intended host-plant examples, not confirmed
            model classes or a claim that every species is already
            supported.
          </p>
        </div>
      </section>

      <section className="section container benefits">
        <SectionTitle
          eyebrow="A HEALTHIER GROWING HABIT"
          title="More awareness. Less uncertainty."
          body="A thoughtful routine can help you notice changes early and care for plants consistently."
        />

        <div className="benefit-grid">
          {[
            {
              icon: Sun,
              title: 'A little better light',
              description:
                'Understand the light conditions your plants need.',
            },
            {
              icon: Droplets,
              title: 'Water with intention',
              description:
                'Build a consistent watering routine for your plants.',
            },
            {
              icon: Heart,
              title: 'Everyday plant health',
              description:
                'Look for changes and keep a simple care routine.',
            },
            {
              icon: Sprout,
              title: 'Grow with knowledge',
              description:
                'Use trusted educational resources and expert advice.',
            },
          ].map((item) => (
            <div
              className="benefit"
              key={item.title}
            >
              <item.icon />
              <b>{item.title}</b>
              <p>{item.description}</p>
            </div>
          ))}
        </div>
      </section>

      <section className="final-cta">
        <div className="container final-cta-inner">
          <div>
            <Eyebrow>LET'S GET GROWING</Eyebrow>

            <h2>
              Your next healthy harvest
              <br />
              starts with a single leaf.
            </h2>

            <p>
              Choose a plant photo to preview the upload experience.
            </p>
          </div>

          <Link
            to="/upload"
            className="button button-lime"
          >
            Detect Plant Disease
            <ArrowUpRight size={17} />
          </Link>
        </div>
      </section>
    </>
  );
}

// UPLOAD PAGE

export function UploadPage() {
  const {
    file,
    previewUrl,
    setFile,
  } = usePlantly();

  const input = useRef<HTMLInputElement>(null);
  const [error, setError] = useState('');
  const navigate = useNavigate();

  function chooseFile(selectedFile?: File) {
    if (!selectedFile) return;

    if (!selectedFile.type.startsWith('image/')) {
      setError('Please choose an image file such as JPG, PNG, or WEBP.');
      return;
    }

    setError('');
    setFile(selectedFile);
  }

  return (
    <div className="container page-wrap">
      <PageHead
        eyebrow="IMAGE WORKSPACE"
        title="A little insight goes a long way."
        body="Add a clear photo of a leaf from a plant that may be affected by powdery mildew. This prototype previews the image but does not run disease analysis."
      />

      <div className="upload-layout">
        <div className="upload-main">
          <div className="upload-panel">
            <div className="panel-top">
              <div>
                <span className="step-pill">01 / IMAGE</span>
                <h2>Upload a leaf</h2>
                <p>
                  Choose a clear, well-lit leaf photo. The revised
                  project focuses on powdery mildew across multiple
                  host plants.
                </p>
              </div>

              <div className="upload-icon">
                <CloudUpload />
              </div>
            </div>

            {previewUrl ? (
              <div className="selected-preview">
                <img
                  src={previewUrl}
                  alt="Selected plant image preview"
                />

                <div className="selected-overlay">
                  <span>
                    <Check size={15} />
                    Image selected
                  </span>

                  <div>
                    <button
                      className="button button-white button-small"
                      onClick={() => input.current?.click()}
                    >
                      Replace
                    </button>

                    <button
                      className="icon-button"
                      aria-label="Remove image"
                      onClick={() => setFile(null)}
                    >
                      <X />
                    </button>
                  </div>
                </div>
              </div>
            ) : (
              <button
                className="dropzone"
                onClick={() => input.current?.click()}
                onDragOver={(event) => event.preventDefault()}
                onDrop={(event) => {
                  event.preventDefault();
                  chooseFile(event.dataTransfer.files[0]);
                }}
              >
                <span className="drop-icon">
                  <Upload />
                </span>

                <b>Drag and drop your image here</b>
                <span>or browse from your device</span>

                <span className="button button-outline button-small">
                  Browse Files
                </span>

                <small>JPG, PNG or WEBP · Image preview only</small>
              </button>
            )}

            <input
              ref={input}
              type="file"
              accept="image/*"
              hidden
              onChange={(event) =>
                chooseFile(event.target.files?.[0])
              }
            />

            {error && (
              <p
                className="error-text"
                role="alert"
              >
                <AlertCircle size={15} />
                {error}
              </p>
            )}

            <div className="upload-bottom">
              <span>
                <ShieldCheck size={15} />
                Your image stays in this browser session.
              </span>

              <span>
                {file ? file.name : 'No image selected'}
              </span>
            </div>
          </div>

          <Notice>
            <b>Prototype preview only.</b>
            {' '}
            Selecting an image lets you preview it and continue
            to an unavailable-results screen. No disease
            identification, confidence score, or treatment is generated.
          </Notice>
        </div>

        <aside className="tips-panel">
          <Eyebrow>PHOTO TIPS</Eyebrow>

          <h3>
            Help your leaf
            <br />
            come into focus.
          </h3>

          <div className="tip-row">
            <span><Sun /></span>
            <div>
              <b>Natural light</b>
              <p>Use soft daylight and avoid harsh shadows.</p>
            </div>
          </div>

          <div className="tip-row">
            <span><ScanLine /></span>
            <div>
              <b>Keep it in focus</b>
              <p>Hold your camera steady so leaf details are clear.</p>
            </div>
          </div>

          <div className="tip-row">
            <span><Leaf /></span>
            <div>
              <b>Frame the leaf</b>
              <p>Fill most of the frame with the leaf, not the background.</p>
            </div>
          </div>

          <div className="tip-image">
            <img
              src={leafPhoto}
              alt="Close-up green leaf showing natural texture"
            />
          </div>
        </aside>
      </div>

      <div className="upload-actions">
        <Link
          to="/"
          className="text-action"
        >
          Back to home
        </Link>

        <Button
          className="button-lime"
          disabled={!file}
          onClick={() => navigate({ to: '/results' })}
        >
          Analyse Plant
          <ArrowRight size={17} />
        </Button>
      </div>
    </div>
  );
}

// RESULTS PAGE

export function ResultsPage() {
  const {
    file,
    previewUrl,
  } = usePlantly();

  return (
    <div className="container page-wrap">
      <PageHead
        eyebrow="IMAGE REVIEW"
        title="Your image is ready."
        body="The visual prototype can preserve your selected image, but the disease-analysis service is not connected."
      />

      <Notice>
        <b>Awaiting Flask connection.</b>
        {' '}
        Powdery mildew identification, confidence scores,
        and plant-specific treatment recommendations are
        unavailable in this standalone frontend.
      </Notice>

      <div className="results-layout">
        <div className="result-image-card">
          <div className="card-heading">
            <span>YOUR UPLOADED IMAGE</span>
            <span className="status-neutral">Preview only</span>
          </div>

          {previewUrl ? (
            <img
              src={previewUrl}
              alt="Your selected plant image"
            />
          ) : (
            <div className="empty-image">
              <ImageIcon />
              <p>No image is currently selected.</p>

              <Link
                to="/upload"
                className="text-action"
              >
                Choose an image
                <ArrowRight size={15} />
              </Link>
            </div>
          )}

          <div className="file-meta">
            <FileImage size={16} />
            <span>{file?.name ?? 'No file selected'}</span>
          </div>
        </div>

        <div className="result-details">
          <div className="unavailable-card">
            <div className="unavailable-icon">
              <ScanLine />
            </div>

            <div>
              <span className="label-muted">
                DISEASE IDENTIFICATION
              </span>
              <h3>Not available yet</h3>
              <p>
                The model inference endpoint is not connected
                to this prototype.
              </p>
            </div>

            <span className="status-neutral">
              Awaiting connection
            </span>
          </div>

          <div className="unavailable-card">
            <div className="unavailable-icon">
              <ShieldCheck />
            </div>

            <div>
              <span className="label-muted">CONFIDENCE</span>
              <h3>—</h3>
              <p>
                No prediction has been generated, so no
                confidence score is shown.
              </p>
            </div>
          </div>

          <div className="unavailable-card">
            <div className="unavailable-icon">
              <Sprout />
            </div>

            <div>
              <span className="label-muted">
                TREATMENT RECOMMENDATION
              </span>
              <h3>Not available yet</h3>
              <p>
                Disease-specific treatment guidance requires
                a verified result and expert review.
              </p>
            </div>
          </div>
        </div>
      </div>

      <p className="disclaimer">
        <AlertCircle size={16} />
        This screen is a frontend placeholder, not a diagnosis.
        Always verify plant-health concerns with a qualified
        agricultural expert.
      </p>

      <div className="results-actions">
        <Link
          to="/upload"
          className="button button-lime"
        >
          Analyse Another Image
          <ArrowRight size={16} />
        </Link>

        <Link
          to="/history"
          className="button button-outline"
        >
          History
          <Clock3 size={16} />
        </Link>
      </div>
    </div>
  );
}

// LOGIN AND REGISTER

export function LoginPage() {
  return <AuthPage mode="login" />;
}

export function RegisterPage() {
  return <AuthPage mode="register" />;
}

function AuthPage({
  mode,
}: {
  mode: 'login' | 'register';
}) {
  const [show, setShow] = useState(false);
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [name, setName] = useState('');
  const [message, setMessage] = useState('');

  const register = mode === 'register';

  return (
    <div className="auth-wrap">
      <div className="auth-art">
        <img
          src={heroPhoto}
          alt="Sunlit green fields"
        />

        <div className="auth-quote">
          <Leaf />
          <h2>Grow with a little more clarity.</h2>
          <p>
            Small observations can make a meaningful
            difference to plant care.
          </p>
        </div>
      </div>

      <div className="auth-form-wrap">
        <div className="auth-form">
          <Eyebrow>YOUR PLANTLY SPACE</Eyebrow>

          <h1>
            {register
              ? 'Create your account'
              : 'Welcome back.'}
          </h1>

          <p>
            {register
              ? 'A place for your plant-care journey.'
              : 'Sign in to continue to your Plantly space.'}
          </p>

          <form
            onSubmit={(event) => {
              event.preventDefault();

              setMessage(
                'Account access is unavailable in this standalone prototype. The original Flask application is not connected.'
              );
            }}
          >
            {register && (
              <label>
                Full name

                <input
                  value={name}
                  onChange={(event) => setName(event.target.value)}
                  placeholder="Your name"
                  required
                  minLength={2}
                />
              </label>
            )}

            <label>
              Email address

              <input
                type="email"
                value={email}
                onChange={(event) => setEmail(event.target.value)}
                placeholder="you@example.com"
                required
              />
            </label>

            <label>
              Password

              <div className="password-field">
                <input
                  type={show ? 'text' : 'password'}
                  value={password}
                  onChange={(event) =>
                    setPassword(event.target.value)
                  }
                  placeholder="At least 8 characters"
                  required
                  minLength={8}
                />

                <button
                  type="button"
                  onClick={() => setShow(!show)}
                  aria-label={
                    show ? 'Hide password' : 'Show password'
                  }
                >
                  {show ? <EyeOff /> : <Eye />}
                </button>
              </div>
            </label>

            {register && (
              <p className="form-hint">
                Use at least 8 characters. Your details
                will not be submitted or stored.
              </p>
            )}

            <Button
              className="button-lime auth-submit"
              type="submit"
            >
              {register ? 'Create account' : 'Log in'}
              <ArrowRight size={16} />
            </Button>
          </form>

          {message && (
            <Notice>
              <b>Not connected.</b>
              {' '}
              {message}
            </Notice>
          )}

          <p className="auth-switch">
            {register
              ? 'Already have an account?'
              : 'New to Plantly?'}
            {' '}

            <Link to={register ? '/login' : '/register'}>
              {register ? 'Log in' : 'Create an account'}
            </Link>
          </p>

          <div className="auth-unavailable">
            <LockKeyhole size={15} />
            Authentication is unavailable without the original
            Flask application.
          </div>
        </div>
      </div>
    </div>
  );
}

// PROFILE PAGE

export function ProfilePage() {
  return (
    <div className="container page-wrap">
      <PageHead
        eyebrow="YOUR SPACE"
        title="Your plant-care space."
        body="A home for your account details and activity, once the original application is connected."
      />

      <div className="signed-out-card">
        <div className="signed-icon">
          <CircleUserRound />
        </div>

        <h2>You're not signed in.</h2>

        <p>
          Profile information and account activity are
          unavailable in this standalone prototype.
        </p>

        <Link
          to="/login"
          className="button button-lime"
        >
          Go to log in
          <ArrowRight size={16} />
        </Link>
      </div>
    </div>
  );
}

// HISTORY PAGE

export function HistoryPage() {
  return (
    <div className="container page-wrap">
      <PageHead
        eyebrow="YOUR ACTIVITY"
        title="Prediction history."
        body="A clear record of images you have explored, when history storage is connected."
      />

      <div className="history-toolbar">
        <div className="search-placeholder">
          <Search size={17} />
          Search history
        </div>

        <span className="status-neutral">No records</span>
      </div>

      <div className="empty-state">
        <div className="empty-state-icon">
          <History />
        </div>

        <h2>No predictions yet.</h2>

        <p>
          Your prediction history is empty. This prototype
          does not save prediction records.
        </p>

        <Link
          to="/upload"
          className="button button-lime"
        >
          Upload a leaf
          <ArrowRight size={16} />
        </Link>
      </div>
    </div>
  );
}

// ADMIN PAGE

export function AdminPage() {
  const stats = [
    'Total predictions',
    'Registered users',
    'Supported categories',
    'Recent activity',
  ];

  return (
    <div className="container page-wrap">
      <PageHead
        eyebrow="ADMINISTRATION"
        title="Project overview."
        body="An administration layout preview. Administrative access and live project analytics are not connected."
      />

      <div className="admin-banner">
        <div>
          <LayoutDashboard />

          <div>
            <b>Admin access unavailable</b>
            <span>
              This standalone prototype does not authenticate
              administrators or load database records.
            </span>
          </div>
        </div>

        <span className="status-neutral">
          Preview mode
        </span>
      </div>

      <div className="admin-stat-grid">
        {stats.map((stat) => (
          <div
            className="admin-stat"
            key={stat}
          >
            <span>{stat}</span>
            <strong>—</strong>
            <small>Unavailable</small>
          </div>
        ))}
      </div>

      <div className="admin-empty">
        <div className="empty-state-icon">
          <LayoutDashboard />
        </div>

        <h2>No administrative records</h2>

        <p>
          Statistics, user records, and prediction activity
          will appear only after a secure backend connection
          is implemented.
        </p>
      </div>
    </div>
  );
}

// ABOUT PAGE

export function AboutPage() {
  return (
    <div>
      <section className="about-hero">
        <div className="container about-hero-inner">
          <div>
            <Eyebrow>ABOUT PLANTLY</Eyebrow>

            <h1>
              Small leaf.
              <br />
              <em>Big possibilities.</em>
            </h1>

            <p>
              Plant health starts with paying attention.
              Plantly is a student project exploring how
              image-based screening and practical care
              education could support growers.
            </p>
          </div>

          <img
            src={diseasePhoto}
            alt="Illustrative close-up leaf texture"
          />
        </div>
      </section>

      <section className="section container about-content">
        <div>
          <Eyebrow>THE PURPOSE</Eyebrow>
          <h2>A more thoughtful way to notice plant health.</h2>
        </div>

        <div>
          <p>
            Plantly is designed around a simple idea: a clear
            image can be a useful starting point for a
            conversation about plant health. The planned
            workflow accepts a leaf image, processes it
            through an image-classification model, and
            presents a result for further verification.
          </p>

          <p>
            This frontend is a standalone visual prototype.
            It does not connect to the original Flask
            application, run model inference, store accounts,
            or provide disease-specific treatment results.
          </p>
        </div>
      </section>

      <section className="section section-soft">
        <div className="container">
          <SectionTitle
            eyebrow="THE SCREENING WORKFLOW"
            title="From leaf image to informed next steps."
          />

          <div className="steps-grid">
            {[
              {
                n: '01',
                icon: Upload,
                title: 'Choose a leaf image',
                body: 'A clear photo is selected and previewed in the browser.',
              },
              {
                n: '02',
                icon: FlaskConical,
                title: 'Model screening',
                body: 'The planned model will screen for powdery mildew across selected host plants. Inference is not connected here.',
              },
              {
                n: '03',
                icon: BookOpen,
                title: 'Review and verify',
                body: 'Any future result should be interpreted carefully and checked with an agricultural expert.',
              },
            ].map((step) => (
              <article
                className="step-card"
                key={step.n}
              >
                <div className="step-top">
                  <span>{step.n}</span>
                  <step.icon />
                </div>

                <h3>{step.title}</h3>
                <p>{step.body}</p>
              </article>
            ))}
          </div>
        </div>
      </section>

      <section className="section container scope-section">
        <div className="scope-card">
          <div>
            <Eyebrow>MODEL SCOPE</Eyebrow>

            <h2>
              One disease.
              <br />
              <em>Many host plants.</em>
            </h2>

            <p>
              The revised project focuses on one disease:
              powdery mildew, across multiple host plants.
              The earlier 38-category model does not
              represent this new scope and must be
              redesigned and retrained using a
              purpose-built dataset.
            </p>
          </div>

          <div className="scope-number">
            <strong>01</strong>
            <span>target disease: powdery mildew</span>
          </div>
        </div>

        <Notice>
          <b>Important limitation:</b>
          {' '}
          Image classification can be affected by lighting,
          image quality, overlapping symptoms, and
          conditions outside the training categories.
          Seek expert verification before acting on a
          suspected disease.
        </Notice>
      </section>
    </div>
  );
}

// PLANT CARE PAGE

const careItems = [
  {
    category: 'Watering',
    icon: Droplets,
    title: 'Water deeply, then allow the soil to breathe',
    body: 'Check soil moisture before watering. Many plants do better with a thorough watering followed by an appropriate drying period rather than frequent light sprinkling.',
  },
  {
    category: 'Light',
    icon: Sun,
    title: 'Match light to the plant',
    body: 'Observe how sunlight moves through your space. Introduce plants to brighter conditions gradually to reduce stress.',
  },
  {
    category: 'Soil',
    icon: Shovel,
    title: 'Start with healthy, well-draining soil',
    body: 'Choose a growing medium suited to the plant and container. Ensure excess water can drain away.',
  },
  {
    category: 'Hygiene',
    icon: Wind,
    title: 'Keep tools and growing spaces clean',
    body: 'Remove fallen plant debris, clean tools between plants, and avoid moving potentially contaminated soil around the garden.',
  },
  {
    category: 'Prevention',
    icon: ShieldCheck,
    title: 'Make regular plant checks a habit',
    body: 'Look at both sides of leaves and inspect stems and new growth. Note changes over time and isolate a plant if you suspect a spreading issue.',
  },
  {
    category: 'Prevention',
    icon: Bug,
    title: 'Encourage a balanced growing environment',
    body: 'Give plants suitable spacing and airflow. Check for pests regularly and identify them before choosing a control method.',
  },
];

export function CarePage() {
  const [filter, setFilter] = useState('All');

  const filters = [
    'All',
    'Watering',
    'Light',
    'Soil',
    'Hygiene',
    'Prevention',
  ];

  const filteredItems = careItems.filter(
    (item) =>
      filter === 'All' || item.category === filter
  );

  return (
    <div className="container page-wrap">
      <PageHead
        eyebrow="PLANT CARE NOTES"
        title="Better habits. Healthier growth."
        body="Simple, general guidance to support everyday plant care. These tips are educational and are not disease-specific treatment recommendations."
      />

      <div
        className="care-filter"
        role="group"
        aria-label="Filter plant care topics"
      >
        {filters.map((item) => (
          <button
            key={item}
            className={
              filter === item
                ? 'filter-chip selected'
                : 'filter-chip'
            }
            onClick={() => setFilter(item)}
          >
            {item}
          </button>
        ))}
      </div>

      <div className="care-grid">
        {filteredItems.map((item) => (
          <article
            className="care-card"
            key={item.title}
          >
            <div className="care-icon">
              <item.icon />
            </div>

            <span className="care-category">
              {item.category}
            </span>

            <h3>{item.title}</h3>
            <p>{item.body}</p>
          </article>
        ))}
      </div>

      <Notice>
        <b>General education only.</b>
        {' '}
        The guidance above is not a diagnosis or a treatment
        plan for a specific disease. For a suspected crop
        disease, consult a qualified agricultural
        professional or local extension service.
      </Notice>

      <div className="care-cta">
        <div>
          <Eyebrow>HAVE A LEAF PHOTO?</Eyebrow>

          <h2>Start with a clear image.</h2>

          <p>
            Preview an image in the standalone upload experience.
          </p>
        </div>

        <Link
          to="/upload"
          className="button button-lime"
        >
          Upload a leaf
          <ArrowRight size={16} />
        </Link>
      </div>
    </div>
  );
}
