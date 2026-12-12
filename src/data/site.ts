export const site = {
  name: "Decyphr",
  tagline: "IT and business consulting with a non-legacy approach.",
  description: "Our bespoke IT consulting solutions employ an unconventional approach to take your business to the next level.",
  nav: [
    { label: "Home", href: "/" },
    { label: "About Us", href: "/about-us/" },
    { label: "Services", href: "/services/" },
    { label: "Blog", href: "/blog/" },
    { label: "Careers", href: "/careers/" },
    { label: "Contact Us", href: "/contact-us/" },
  ],
  company: [
    { label: "Home", href: "/" },
    { label: "About Us", href: "/about-us/" },
    { label: "Services", href: "/services/" },
    { label: "Blog", href: "/blog/" },
    { label: "Careers", href: "/careers/" },
    { label: "Contact Us", href: "/contact-us/" },
  ],
  contact: {
    email: "info@decyphr.com",
    phone: "+91-6363234204",
    address: "8th M, Jayanagar, Bangalore - 41, India",
    hours: "Monday – Saturday, 9 AM – 11 PM (Sunday closed)",
  },
  social: [] as { label: string; href: string }[],
  legal: [
    { label: "Privacy Policy", href: "/privacy-policy/" },
  ],
  copyright: "Decyphr Private Limited",
  // Forms post to Web3Forms. Get a free access key at https://web3forms.com and paste it below.
  form: {
    endpoint: "https://api.web3forms.com/submit",
    accessKey: "PASTE_REAL_KEY",
    thanksUrl: "https://decyphr.pages.dev/thanks",
  },
};
