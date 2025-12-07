import React, { useState, useEffect, useRef } from 'react';
import { Brain, Heart, Lightbulb, Scale, Send, RefreshCw, BarChart3 } from 'lucide-react';

const CouncilOfMind = () => {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState('');
  const [isProcessing, setIsProcessing] = useState(false);
  const [showAnalysis, setShowAnalysis] = useState(false);
  const messagesEndRef = useRef(null);

  const agents = {
    rational: {
      name: 'Rational Mind',
      icon: Brain,
      color: 'blue',
      bgColor: 'bg-blue-50',
      borderColor: 'border-blue-300',
      textColor: 'text-blue-700',
      personality: 'logical, analytical, focuses on facts, data, and structured thinking'
    },
    emotional: {
      name: 'Emotional Mind',
      icon: Heart,
      color: 'rose',
      bgColor: 'bg-rose-50',
      borderColor: 'border-rose-300',
      textColor: 'text-rose-700',
      personality: 'empathetic, intuitive, focuses on feelings, relationships, and personal values'
    },
    creative: {
      name: 'Creative Mind',
      icon: Lightbulb,
      color: 'amber',
      bgColor: 'bg-amber-50',
      borderColor: 'border-amber-300',
      textColor: 'text-amber-700',
      personality: 'innovative, imaginative, thinks outside the box, explores unconventional solutions'
    }
  };

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const generateResponse = (agent, dilemma, previousResponses = []) => {
    const agentInfo = agents[agent];
    const responses = {
      rational: [
        `Let me analyze this logically. ${dilemma.includes('career') ? 'From a career perspective, we need to weigh factors like growth potential, financial stability, and long-term prospects.' : dilemma.includes('relationship') ? 'We should examine the practical aspects: compatibility, shared goals, and sustainable commitment patterns.' : 'Let\'s break this down into quantifiable factors and assess each systematically.'}`,
        `Here's my structured assessment:\n\n**Pros:** ${dilemma.includes('change') ? 'New opportunities for growth, fresh perspectives, potential for improvement' : 'Stability, proven track record, familiar environment'}\n\n**Cons:** ${dilemma.includes('change') ? 'Uncertainty, risk factors, adjustment period required' : 'Potential stagnation, missed opportunities, comfort zone limitations'}\n\n**Recommendation:** ${dilemma.includes('should') ? 'Create a decision matrix with weighted criteria to evaluate objectively.' : 'Gather more data points before committing to a course of action.'}`,
        `The logical framework suggests ${dilemma.includes('leave') || dilemma.includes('quit') ? 'calculating the opportunity cost and evaluating whether the expected value justifies the transition.' : dilemma.includes('start') ? 'conducting a feasibility analysis with clear success metrics.' : 'establishing measurable outcomes to guide your decision.'}`,
      ],
      emotional: [
        `I sense there's more beneath the surface here. ${dilemma.includes('scared') || dilemma.includes('afraid') ? 'Your fear is valid—it\'s your intuition protecting you.' : dilemma.includes('happy') ? 'Your joy is telling you something important about alignment with your values.' : 'How does this situation make you feel in your heart?'}`,
        `Let's honor your feelings about this. ${dilemma.includes('relationship') ? 'Relationships thrive on emotional connection and mutual understanding. What does your heart tell you about this person?' : dilemma.includes('passion') ? 'Passion is fuel for the soul. Life is too short to ignore what makes you come alive.' : 'Your emotional response is data too—often the most honest kind.'}`,
        `Consider the human element: ${dilemma.includes('people') || dilemma.includes('family') ? 'The people you care about are affected by this choice. What kind of life do you want to share with them?' : dilemma.includes('dream') ? 'Your dreams matter. They reflect your deepest values and aspirations.' : 'Will this decision bring you closer to the person you want to become?'}`,
      ],
      creative: [
        `What if we reframe this entirely? ${dilemma.includes('either') || dilemma.includes('or') ? 'Maybe this isn\'t an either/or situation—what would a third option look like?' : dilemma.includes('stuck') ? 'Sometimes feeling stuck means you\'re on the verge of a breakthrough. What unconventional approach haven\'t you considered?' : 'Let\'s think beyond the obvious paths here.'}`,
        `Here's an interesting angle: ${dilemma.includes('career') ? 'What if you could design your ideal career from scratch, ignoring all "shoulds"? What would it look like?' : dilemma.includes('change') ? 'Change is the universe nudging you toward evolution. What if this is an invitation, not a problem?' : 'What would your future self—five years from now—say about this moment?'}`,
        `Let me offer a creative perspective: ${dilemma.includes('safe') || dilemma.includes('risk') ? 'The "safe" path has risks too—the risk of regret, stagnation, unfulfilled potential. What if the riskier path is actually the safer bet for your soul?' : dilemma.includes('start') ? 'Every expert was once a beginner who refused to give up. What small experiment could you run to test this idea?' : 'What metaphor captures your situation? Sometimes answering that unlocks new insights.'}`,
      ]
    };

    const responseSet = responses[agent];
    const index = Math.min(previousResponses.length, responseSet.length - 1);
    return responseSet[index];
  };

  const generateSynthesis = (dilemma) => {
    const syntheses = [
      `After hearing from all three voices, here's what emerges:\n\nYour Rational Mind provides the framework for sound decision-making, your Emotional Mind connects you to what truly matters, and your Creative Mind opens new possibilities.\n\nThe path forward isn't about choosing one voice over the others—it's about integrating their wisdom. ${dilemma.includes('should') ? 'Consider making a small, reversible step first. Test the waters while honoring both logic and feeling.' : 'Trust that you have all the information you need within you already.'}`,
      `The council has spoken, and here's the synthesis:\n\nLogic says to be strategic. Heart says to be authentic. Creativity says to be bold.\n\nAll three are right. The best decisions integrate all three perspectives. ${dilemma.includes('change') ? 'Change is both a risk and an opportunity—embrace both truths.' : 'Whatever you choose, choose with full awareness of what each voice is telling you.'}\n\nYou're not meant to silence any voice—you're meant to conduct them like an orchestra.`,
      `Bringing it all together:\n\nYour logical mind, emotional core, and creative spirit have each shared their truth. The real wisdom lies in the space between them.\n\n${dilemma.includes('afraid') || dilemma.includes('scared') ? 'Courage isn\'t the absence of fear—it\'s taking action while honoring your fear as valuable information.' : dilemma.includes('excited') ? 'Your excitement is pointing toward something meaningful. Let logic help you plan the journey while creativity helps you enjoy it.' : 'Each voice has given you a piece of the puzzle.'}\n\nTrust yourself. You already know what to do—we're just helping you hear it more clearly.`
    ];
    
    return syntheses[Math.floor(Math.random() * syntheses.length)];
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!input.trim() || isProcessing) return;

    const userMessage = input.trim();
    setInput('');
    setIsProcessing(true);

    setMessages(prev => [...prev, {
      type: 'user',
      content: userMessage,
      timestamp: new Date()
    }]);

    await new Promise(resolve => setTimeout(resolve, 500));

    const agentResponses = [];
    
    for (const [agentKey, agent] of Object.entries(agents)) {
      await new Promise(resolve => setTimeout(resolve, 1200));
      const response = generateResponse(agentKey, userMessage, messages.filter(m => m.agent === agentKey));
      const message = {
        type: 'agent',
        agent: agentKey,
        content: response,
        timestamp: new Date()
      };
      agentResponses.push(message);
      setMessages(prev => [...prev, message]);
    }

    await new Promise(resolve => setTimeout(resolve, 1000));

    const synthesis = generateSynthesis(userMessage);
    setMessages(prev => [...prev, {
      type: 'synthesis',
      content: synthesis,
      timestamp: new Date()
    }]);

    setIsProcessing(false);
  };

  const calculateMindDistribution = () => {
    const agentMessages = messages.filter(m => m.type === 'agent');
    const counts = {
      rational: agentMessages.filter(m => m.agent === 'rational').length,
      emotional: agentMessages.filter(m => m.agent === 'emotional').length,
      creative: agentMessages.filter(m => m.agent === 'creative').length
    };
    const total = counts.rational + counts.emotional + counts.creative;
    
    if (total === 0) return null;
    
    return {
      rational: Math.round((counts.rational / total) * 100),
      emotional: Math.round((counts.emotional / total) * 100),
      creative: Math.round((counts.creative / total) * 100)
    };
  };

  const resetConversation = () => {
    setMessages([]);
    setShowAnalysis(false);
  };

  const distribution = calculateMindDistribution();

  return (
    <div className="min-h-screen bg-gradient-to-br from-indigo-50 via-purple-50 to-pink-50 p-4">
      <div className="max-w-5xl mx-auto">
        {/* Header */}
        <div className="bg-white rounded-2xl shadow-xl p-6 mb-6">
          <div className="flex items-center justify-between">
            <div>
              <h1 className="text-3xl font-bold text-gray-800 mb-2">Council of the Mind</h1>
              <p className="text-gray-600">Your inner voices collaborating to help you find clarity</p>
            </div>
            <div className="flex gap-2">
              {distribution && (
                <button
                  onClick={() => setShowAnalysis(!showAnalysis)}
                  className="flex items-center gap-2 px-4 py-2 bg-indigo-100 text-indigo-700 rounded-lg hover:bg-indigo-200 transition-colors"
                >
                  <BarChart3 className="w-4 h-4" />
                  Analysis
                </button>
              )}
              {messages.length > 0 && (
                <button
                  onClick={resetConversation}
                  className="flex items-center gap-2 px-4 py-2 bg-gray-100 text-gray-700 rounded-lg hover:bg-gray-200 transition-colors"
                >
                  <RefreshCw className="w-4 h-4" />
                  Reset
                </button>
              )}
            </div>
          </div>
        </div>

        {/* Mind Distribution Analysis */}
        {showAnalysis && distribution && (
          <div className="bg-white rounded-2xl shadow-xl p-6 mb-6">
            <h2 className="text-xl font-bold text-gray-800 mb-4 flex items-center gap-2">
              <BarChart3 className="w-5 h-5" />
              Mind Distribution
            </h2>
            <div className="space-y-4">
              {Object.entries(agents).map(([key, agent]) => {
                const Icon = agent.icon;
                const percentage = distribution[key];
                return (
                  <div key={key}>
                    <div className="flex items-center justify-between mb-2">
                      <div className="flex items-center gap-2">
                        <Icon className={`w-5 h-5 text-${agent.color}-600`} />
                        <span className="font-medium text-gray-700">{agent.name}</span>
                      </div>
                      <span className={`font-bold text-${agent.color}-600`}>{percentage}%</span>
                    </div>
                    <div className="w-full bg-gray-200 rounded-full h-3">
                      <div
                        className={`bg-${agent.color}-500 h-3 rounded-full transition-all duration-500`}
                        style={{ width: `${percentage}%` }}
                      />
                    </div>
                  </div>
                );
              })}
            </div>
            <p className="text-sm text-gray-600 mt-4">
              This shows how much each voice has contributed to the discussion so far.
            </p>
          </div>
        )}

        {/* Chat Container */}
        <div className="bg-white rounded-2xl shadow-xl overflow-hidden">
          <div className="h-[500px] overflow-y-auto p-6 space-y-4">
            {messages.length === 0 ? (
              <div className="h-full flex flex-col items-center justify-center text-center">
                <div className="flex gap-4 mb-6">
                  <Brain className="w-12 h-12 text-blue-500" />
                  <Heart className="w-12 h-12 text-rose-500" />
                  <Lightbulb className="w-12 h-12 text-amber-500" />
                </div>
                <h3 className="text-xl font-semibold text-gray-700 mb-2">
                  Welcome to Your Inner Council
                </h3>
                <p className="text-gray-600 max-w-md mb-6">
                  Share a dilemma, question, or decision you're facing. Three distinct voices—Rational, Emotional, and Creative—will discuss it and help you find clarity.
                </p>
                <div className="text-sm text-gray-500 space-y-2">
                  <p className="font-medium">Try asking:</p>
                  <p>• "Should I quit my job to pursue my passion?"</p>
                  <p>• "I'm afraid to start a new relationship"</p>
                  <p>• "How do I balance career and personal life?"</p>
                </div>
              </div>
            ) : (
              messages.map((message, idx) => {
                if (message.type === 'user') {
                  return (
                    <div key={idx} className="flex justify-end">
                      <div className="bg-indigo-600 text-white rounded-2xl rounded-tr-sm px-4 py-3 max-w-2xl">
                        {message.content}
                      </div>
                    </div>
                  );
                } else if (message.type === 'agent') {
                  const agent = agents[message.agent];
                  const Icon = agent.icon;
                  return (
                    <div key={idx} className="flex gap-3">
                      <div className={`w-10 h-10 rounded-full ${agent.bgColor} flex items-center justify-center flex-shrink-0`}>
                        <Icon className={`w-5 h-5 ${agent.textColor}`} />
                      </div>
                      <div className="flex-1">
                        <div className="flex items-center gap-2 mb-1">
                          <span className={`font-semibold ${agent.textColor}`}>{agent.name}</span>
                        </div>
                        <div className={`${agent.bgColor} ${agent.borderColor} border-2 rounded-2xl rounded-tl-sm px-4 py-3`}>
                          <p className="text-gray-700 whitespace-pre-line">{message.content}</p>
                        </div>
                      </div>
                    </div>
                  );
                } else {
                  return (
                    <div key={idx} className="flex gap-3">
                      <div className="w-10 h-10 rounded-full bg-gradient-to-br from-indigo-500 via-purple-500 to-pink-500 flex items-center justify-center flex-shrink-0">
                        <Scale className="w-5 h-5 text-white" />
                      </div>
                      <div className="flex-1">
                        <div className="flex items-center gap-2 mb-1">
                          <span className="font-semibold bg-gradient-to-r from-indigo-600 via-purple-600 to-pink-600 bg-clip-text text-transparent">
                            Synthesis
                          </span>
                        </div>
                        <div className="bg-gradient-to-br from-indigo-50 via-purple-50 to-pink-50 border-2 border-purple-200 rounded-2xl rounded-tl-sm px-4 py-3">
                          <p className="text-gray-700 whitespace-pre-line">{message.content}</p>
                        </div>
                      </div>
                    </div>
                  );
                }
              })
            )}
            {isProcessing && (
              <div className="flex gap-3">
                <div className="w-10 h-10 rounded-full bg-gray-100 flex items-center justify-center">
                  <div className="w-5 h-5 border-2 border-gray-300 border-t-gray-600 rounded-full animate-spin" />
                </div>
                <div className="bg-gray-50 border-2 border-gray-200 rounded-2xl px-4 py-3">
                  <p className="text-gray-500">The council is deliberating...</p>
                </div>
              </div>
            )}
            <div ref={messagesEndRef} />
          </div>

          {/* Input Area */}
          <div className="border-t border-gray-200 p-4">
            <form onSubmit={handleSubmit} className="flex gap-2">
              <input
                type="text"
                value={input}
                onChange={(e) => setInput(e.target.value)}
                placeholder="Share your dilemma or question..."
                className="flex-1 px-4 py-3 border-2 border-gray-200 rounded-xl focus:outline-none focus:border-indigo-500 transition-colors"
                disabled={isProcessing}
              />
              <button
                type="submit"
                disabled={!input.trim() || isProcessing}
                className="px-6 py-3 bg-indigo-600 text-white rounded-xl hover:bg-indigo-700 disabled:bg-gray-300 disabled:cursor-not-allowed transition-colors flex items-center gap-2"
              >
                <Send className="w-5 h-5" />
              </button>
            </form>
          </div>
        </div>

        {/* Legend */}
        <div className="mt-6 bg-white rounded-2xl shadow-xl p-6">
          <h3 className="text-lg font-semibold text-gray-800 mb-4">Meet Your Inner Council</h3>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            {Object.entries(agents).map(([key, agent]) => {
              const Icon = agent.icon;
              return (
                <div key={key} className={`${agent.bgColor} ${agent.borderColor} border-2 rounded-xl p-4`}>
                  <div className="flex items-center gap-2 mb-2">
                    <Icon className={`w-6 h-6 ${agent.textColor}`} />
                    <span className={`font-semibold ${agent.textColor}`}>{agent.name}</span>
                  </div>
                  <p className="text-sm text-gray-600">{agent.personality}</p>
                </div>
              );
            })}
          </div>
        </div>
      </div>
    </div>
  );
};

export default CouncilOfMind;