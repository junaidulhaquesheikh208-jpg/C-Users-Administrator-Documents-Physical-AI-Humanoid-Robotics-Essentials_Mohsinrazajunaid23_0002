import type {SidebarsConfig} from '@docusaurus/plugin-content-docs';

const sidebars: SidebarsConfig = {
  textbookSidebar: [
    'intro',
    {
      type: 'category',
      label: 'Physical AI & Humanoid Robotics',
      items: [
        'module-1/chapter-1',
        'module-2/chapter-2',
        'module-3/chapter-3',
        'module-4/chapter-4',
        'module-5/chapter-5',
        'module-6/chapter-6',
        'module-7/chapter-7',
        'module-8/chapter-8',
        'module-9/chapter-9',
        'module-10/chapter-10',
        'module-11/chapter-11',
        'module-12/chapter-12',
        'module-13/chapter-13',
        'module-14/chapter-14',
        'module-15/chapter-15',
      ],
    },
    {
      type: 'category',
      label: 'Research Papers',
      items: [
        {
          type: 'category',
          label: 'AI-Native Spec-First Development',
          items: [
            'papers/paper-001-ai-native-spec-first/SPECIFICATION',
            'papers/paper-001-ai-native-spec-first/CLARIFICATION',
          ],
        },
        {
          type: 'category',
          label: 'AI in K-12 Classroom Efficiency',
          items: [
            'research/ai-k12-classroom-efficiency/index',
            'research/ai-k12-classroom-efficiency/executive-summary',
            'research/ai-k12-classroom-efficiency/faq',
            'research/ai-k12-classroom-efficiency/glossary',
            'research/ai-k12-classroom-efficiency/references',
            {
              type: 'category',
              label: 'Appendices',
              items: [
                'research/ai-k12-classroom-efficiency/appendices/methodology',
                'research/ai-k12-classroom-efficiency/appendices/case-studies',
                'research/ai-k12-classroom-efficiency/appendices/evaluation-criteria',
              ],
            },
          ],
        },
      ],
    },
  ],
};

export default sidebars;
